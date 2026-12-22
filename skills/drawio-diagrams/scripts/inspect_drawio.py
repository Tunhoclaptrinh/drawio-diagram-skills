#!/usr/bin/env python3
"""Inspect editable draw.io structure; optionally check a pure numbered CFG page."""
import argparse
import base64
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
import math
from urllib.parse import unquote
import xml.etree.ElementTree as ET
import zlib


def models(path):
    root = ET.parse(path).getroot()
    if root.tag == "mxGraphModel":
        return [("Page-1", root)]
    result = []
    for i, page in enumerate(root.findall("diagram"), 1):
        model = page.find("mxGraphModel")
        if model is None:
            value = (page.text or "").strip()
            if not value:
                raise ValueError(f"Page {i} has no model")
            if value.startswith("<"):
                model = ET.fromstring(value)
            else:
                decoded = base64.b64decode(re.sub(r"\s+", "", value), validate=True)
                model = ET.fromstring(unquote(zlib.decompress(decoded, -15).decode()))
        if model.tag != "mxGraphModel":
            raise ValueError(f"Page {i} is not an mxGraphModel")
        result.append((page.get("name", f"Page-{i}"), model))
    if not result:
        raise ValueError("No diagram pages found")
    return result


def inspect(name, model, numbered=False):
    parents = {child: parent for parent in model.iter() for child in parent}
    cells = {}
    aliases = {}
    errors, warnings = [], []
    for cell in model.iter("mxCell"):
        wrapper = parents.get(cell)
        wrapped = wrapper is not None and wrapper.tag in {"object", "UserObject"}
        cid = wrapper.get("id") if wrapped else cell.get("id")
        if not cid:
            cid = cell.get("id")
        if not cid:
            errors.append("Cell without an ID")
            continue
        if cid in cells:
            errors.append(f"Duplicate cell ID: {cid}")
            continue
        label = wrapper.get("label", cell.get("value", "")) if wrapped else cell.get("value", "")
        cells[cid] = {"xml": cell, "label": html.unescape(re.sub(r"<[^>]+>", "", label)).strip()}
        aliases[cid] = cid
        if cell.get("id"):
            aliases.setdefault(cell.get("id"), cid)
    vertices = {cid: row for cid, row in cells.items() if row["xml"].get("vertex") == "1"}
    edges = []
    for cid, row in cells.items():
        cell = row["xml"]
        parent = cell.get("parent")
        if parent and parent not in aliases:
            errors.append(f"{cid}: unknown parent {parent}")
        if cell.get("edge") != "1":
            continue
        edge = {"id": cid, "label": row["label"]}
        for end in ["source", "target"]:
            ref = cell.get(end)
            if ref and ref not in aliases:
                errors.append(f"{cid}: unknown {end} {ref}")
            elif not ref:
                (errors if numbered else warnings).append(f"{cid}: free {end} endpoint")
            edge[end] = aliases.get(ref, ref)
        edges.append(edge)
    complexity = None
    if numbered:
        numbers = []
        for cid, row in vertices.items():
            style = row["xml"].get("style", "")
            if not ({"ellipse", "shape=ellipse"} & set(style.split(";"))):
                errors.append(f"{cid}: numbered-CFG profile expects a circular node")
            if not re.fullmatch(r"\d+", row["label"]):
                errors.append(f"{cid}: numbered-CFG profile expects a numeric label")
            numbers.append(row["label"])
            geometry = row["xml"].find("mxGeometry")
            if geometry is not None:
                w, h = float(geometry.get("width", 0)), float(geometry.get("height", 0))
                if not (math.isfinite(w) and math.isfinite(h)) or w <= 0 or h <= 0 or abs(w - h) > 1:
                    errors.append(f"{cid}: CFG circle width/height must be equal and positive")
            else:
                errors.append(f"{cid}: CFG node is missing geometry")
        if len(set(numbers)) != len(numbers):
            errors.append("CFG node numbers are not unique")
        outgoing = {cid: [] for cid in vertices}
        incoming = Counter()
        for edge in edges:
            if edge["source"] not in vertices or edge["target"] not in vertices:
                errors.append(f"{edge['id']}: CFG edge endpoints must be CFG nodes")
                continue
            outgoing[edge["source"]].append(edge)
            incoming[edge["target"]] += 1
        for cid, group in outgoing.items():
            if len(group) == 2 and {e["label"] for e in group} != {"T", "F"}:
                errors.append(f"{cid}: course profile requires T/F for a two-way branch")
        entries = [cid for cid in vertices if not incoming[cid]]
        exits = [cid for cid, group in outgoing.items() if not group]
        reached = set()
        if len(entries) == 1:
            pending = [entries[0]]
            while pending:
                node = pending.pop()
                if node in reached:
                    continue
                reached.add(node)
                pending.extend(e["target"] for e in outgoing[node] if e["target"] in vertices)
        can_exit = set()
        if len(exits) == 1:
            pending = [exits[0]]
            predecessors = {cid: [] for cid in vertices}
            for edge in edges:
                if edge["source"] in vertices and edge["target"] in vertices:
                    predecessors[edge["target"]].append(edge["source"])
            while pending:
                node = pending.pop()
                if node in can_exit:
                    continue
                can_exit.add(node)
                pending.extend(predecessors[node])
        if len(can_exit) != len(vertices):
            warnings.append("Some CFG nodes have no path to a common exit")
        if len(entries) == len(exits) == 1 and len(can_exit) == len(vertices) and len(reached) == len(vertices) and not errors:
            complexity = len(edges) - len(vertices) + 2
        else:
            warnings.append("No CC reported: review CFG errors, unique entry/common exit and reachability")
    return {"name": name, "vertices": len(vertices), "edges": len(edges),
            "cyclomatic_complexity_of_drawn_graph": complexity, "errors": errors, "warnings": warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--page", help="Exact page name; omit to inspect all pages")
    parser.add_argument("--numbered-cfg", action="store_true")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    try:
        selected = [(n, m) for n, m in models(args.drawing) if args.page is None or n == args.page]
        if not selected:
            raise ValueError("Requested page not found")
        pages = [inspect(n, m, args.numbered_cfg) for n, m in selected]
        result = {"source": str(args.drawing), "sha256": hashlib.sha256(args.drawing.read_bytes()).hexdigest(),
                  "passed": all(not p["errors"] for p in pages), "pages": pages,
                  "scope": "Structure only; does not validate source semantics, path feasibility or rendered appearance."}
    except (ET.ParseError, ValueError, OSError, zlib.error) as error:
        result = {"source": str(args.drawing), "passed": False, "error": str(error)}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
