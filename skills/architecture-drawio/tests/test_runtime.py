import sys,unittest,tempfile,json,hashlib
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from doctor import viewer_info
from render_drawio import plain_labels,portable_svg
from drawio_common import pages
class RuntimeTests(unittest.TestCase):
    def test_source_archive_requires_provenance(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);viewer=root/"src/main/webapp/js/viewer-static.min.js";viewer.parent.mkdir(parents=True);viewer.write_text("fixture, never executed")
            with self.assertRaisesRegex(ValueError,"requires"):viewer_info(root)
    def test_wrong_viewer_hash_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);v=root/"src/main/webapp/js/viewer-static.min.js";v.parent.mkdir(parents=True);v.write_text("fixture")
            m=root/"source.json";m.write_text(json.dumps({"commit":"fixture","viewer_sha256":"wrong"}))
            with self.assertRaisesRegex(ValueError,"digest"):viewer_info(root,m)
    def test_plain_label_keeps_accents_and_linebreaks(self):
        model=ET.fromstring('<mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/><mxCell id="x" value="&lt;b&gt;Đơn hàng&lt;/b&gt;&lt;br&gt;đã nhận" style="html=1;" vertex="1" parent="1"/></root></mxGraphModel>')
        plain_labels(model)
        self.assertEqual(model.find("root/mxCell[@id='x']").get('value'),"Đơn hàng\nđã nhận")
    def test_svg_must_not_drop_label(self):
        with self.assertRaisesRegex(ValueError,"no SVG text alternative"):
            portable_svg('<svg xmlns="http://www.w3.org/2000/svg"><switch><foreignObject>label</foreignObject></switch></svg>')
    def test_empty_document_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.drawio";p.write_text('<mxfile/>')
            with self.assertRaises(ValueError):pages(p)
if __name__=='__main__':unittest.main()
