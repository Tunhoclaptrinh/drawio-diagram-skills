import sys, tempfile, unittest, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).parents[1]; sys.path.insert(0,str(ROOT/"scripts"))
import sequence_builder as sb
import check_overlap as co
import json, hashlib

class SequenceTest(unittest.TestCase):
    def test_example_builds_with_bce_heads(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"a.drawio"; sb.build(sorted((ROOT/"assets").glob("*.seq")),out)
            styles=" ".join(c.get("style","") for c in ET.parse(out).iter("mxCell"))
        for shape in ("umlActor","umlBoundary","umlControl","umlEntity","umlFrame"):
            self.assertIn("shape="+shape,styles)

    def test_missing_render_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"a.drawio";sb.build([ROOT/"assets/example-borrow.seq"],out)
            with self.assertRaisesRegex(ValueError,"one render"):co.check(out,d)

    def test_stale_render_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"a.drawio";sb.build([ROOT/"assets/example-borrow.seq"],out)
            (Path(d)/"01.render.json").write_text(json.dumps({"sourceSha256":"stale"}))
            with self.assertRaisesRegex(ValueError,"stale"):co.check(out,d)

    def test_tampered_svg_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"a.drawio";sb.build([ROOT/"assets/example-borrow.seq"],out)
            (Path(d)/"01.svg").write_text("tampered")
            (Path(d)/"01.render.json").write_text(json.dumps({"sourceSha256":hashlib.sha256(out.read_bytes()).hexdigest(),"svgSha256":"old"}))
            with self.assertRaisesRegex(ValueError,"SVG"):co.check(out,d)

    def test_bad_source_structure_is_rejected(self):
        cases=["sequenceDiagram", "participant A\nparticipant A", "participant A\nA->>B: unknown", "participant A\nelse invalid", "participant A\nend", "participant A\nloop unclosed", "participant A\nNote over B: unknown"]
        for text in cases:
            with self.subTest(text=text),self.assertRaises(SystemExit):sb.sequence(text,"fixture","fixture")

    def test_unknown_kind_is_rejected(self):
        with self.assertRaises(SystemExit):
            sb.sequence("participant A <<wizard>>","x","x")

    def test_unsupported_line_is_rejected(self):
        with self.assertRaises(SystemExit):
            sb.sequence("participant A\nactivate A","x","x")

if __name__=="__main__": unittest.main()
