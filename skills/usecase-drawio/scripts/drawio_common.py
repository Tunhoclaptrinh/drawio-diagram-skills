"""Native draw.io parsing and provenance for this self-contained skill."""
from pathlib import Path
import base64,hashlib,re,unicodedata,zlib
from urllib.parse import unquote
import xml.etree.ElementTree as ET

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def pages(path):
    root = ET.parse(path).getroot()
    if root.tag == "mxGraphModel":
        return [{"name": Path(path).stem, "id": "page-1", "model": root}]
    if root.tag != "mxfile":
        raise ValueError("Expected an mxfile or mxGraphModel document")
    result = []
    for index, diagram in enumerate(root.findall("diagram"), 1):
        model = diagram.find("mxGraphModel")
        if model is None:
            payload = (diagram.text or "").strip()
            if payload.startswith("<"):
                model = ET.fromstring(payload)
            else:
                raw = zlib.decompress(base64.b64decode(payload), -15).decode("utf-8")
                model = ET.fromstring(unquote(raw))
        if model.tag != "mxGraphModel" or model.find("root") is None:
            raise ValueError(f"Page {index}: mxGraphModel/root missing")
        result.append({"name": diagram.get("name", f"Page {index}"), "id": diagram.get("id", str(index)), "model": model})
    if not result:
        raise ValueError("The drawing has no pages")
    return result

def style(value):
    named, props = [], {}
    for part in value.split(";"):
        if "=" in part:
            key, val = part.split("=", 1)
            props[key] = val
        elif part:
            named.append(part)
    return named, props

def tool_fingerprint():
    """Version and digest of the runtime files that produce checks and renderings."""
    skill = Path(__file__).resolve().parent.parent
    files = sorted([*skill.glob("scripts/*.py"), *skill.glob("assets/themes/*.json"), skill / "VERSION"])
    combined = hashlib.sha256()
    for path in files:
        combined.update(path.relative_to(skill).as_posix().encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    version = (skill / "VERSION").read_text(encoding="utf-8").strip() if (skill / "VERSION").is_file() else "unknown"
    return {"version": version, "sha256": combined.hexdigest(), "files": len(files)}

def slug(value):
    ascii_value = unicodedata.normalize("NFKD", value.replace("đ", "d").replace("Đ", "D")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_value.lower()).strip("-")[:80] or "diagram"

def cells(model):
    records = {}
    for obj in model.find("root"):
        cell = obj if obj.tag == "mxCell" else obj.find("mxCell")
        if cell is None:
            continue
        key = obj.get("id") or cell.get("id")
        if not key or key in records:
            raise ValueError("Missing or duplicate cell ID")
        named, props = style(cell.get("style", ""))
        records[key] = {"id": key, "obj": obj, "cell": cell,
            "label": obj.get("label", cell.get("value", "")), "named": named, "style": props}
    return records
