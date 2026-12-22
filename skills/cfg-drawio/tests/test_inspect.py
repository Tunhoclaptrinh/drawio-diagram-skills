import base64
import importlib.util
from pathlib import Path
import tempfile
import unittest
from urllib.parse import quote
import xml.etree.ElementTree as E
import zlib

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('inspect_drawio',ROOT/'scripts/inspect_drawio.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class InspectTests(unittest.TestCase):
    def graph(self):
        return next(model for name,model in m.models(ROOT/'assets/examples.drawio') if name=='CFG')
    def test_example_pages(self):
        pages=m.models(ROOT/'assets/examples.drawio')
        self.assertEqual(len(pages),3)
        for name,model in pages:self.assertFalse(m.inspect(name,model)['errors'])
    def test_loop_complexity(self):
        model=next(g for n,g in m.models(ROOT/'assets/examples.drawio') if n=='Loop')
        self.assertEqual(m.inspect('Loop',model,True)['cyclomatic_complexity_of_drawn_graph'],3)
    def test_short_circuit_complexity(self):
        model=next(g for n,g in m.models(ROOT/'assets/examples.drawio') if n=='Short circuit')
        self.assertEqual(m.inspect('Short circuit',model,True)['cyclomatic_complexity_of_drawn_graph'],3)
    def test_cc(self):
        self.assertEqual(m.inspect('CFG',self.graph(),True)['cyclomatic_complexity_of_drawn_graph'],2)
    def test_compressed_roundtrip(self):
        raw=quote(E.tostring(self.graph(),encoding='unicode'),safe='').encode()
        compressor=zlib.compressobj(wbits=-15)
        encoded=base64.b64encode(compressor.compress(raw)+compressor.flush()).decode()
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.drawio';p.write_text('<mxfile><diagram name="CFG">'+encoded+'</diagram></mxfile>')
            self.assertEqual(m.inspect('CFG',m.models(p)[0][1],True)['cyclomatic_complexity_of_drawn_graph'],2)
    def test_missing_endpoint(self):
        g=self.graph();g.find(".//mxCell[@edge='1']").set('target','missing')
        self.assertTrue(m.inspect('CFG',g,True)['errors'])
    def test_dangling_edge_after_branch(self):
        g=self.graph();g.find(".//mxCell[@id='c3']").set('target','missing')
        result=m.inspect('CFG',g,True)
        self.assertTrue(result['errors'])
        self.assertIsNone(result['cyclomatic_complexity_of_drawn_graph'])
    def test_duplicate_id(self):
        g=self.graph();g.find(".//mxCell[@id='n2']").set('id','n1')
        self.assertTrue(m.inspect('CFG',g,True)['errors'])
    def test_duplicate_numbers(self):
        g=self.graph();g.find(".//mxCell[@id='n2']").set('value','1')
        self.assertTrue(m.inspect('CFG',g,True)['errors'])
    def test_wrong_branch(self):
        g=self.graph();g.find(".//mxCell[@value='T']").set('value','yes')
        self.assertTrue(m.inspect('CFG',g,True)['errors'])
    def test_not_a_circle(self):
        g=self.graph();g.find(".//mxCell[@id='n1']").set('style','shape=ellipseBogus;')
        self.assertTrue(m.inspect('CFG',g,True)['errors'])
    def test_missing_geometry(self):
        g=self.graph();n=g.find(".//mxCell[@id='n1']");n.remove(n.find('mxGeometry'))
        self.assertTrue(m.inspect('CFG',g,True)['errors'])
    def test_nonfinite_geometry(self):
        g=self.graph();g.find(".//mxCell[@id='n1']/mxGeometry").set('width','nan')
        self.assertTrue(m.inspect('CFG',g,True)['errors'])
    def test_multiple_exits_no_cc(self):
        g=self.graph();g.find('root').remove(g.find(".//mxCell[@id='c4']"))
        self.assertIsNone(m.inspect('CFG',g,True)['cyclomatic_complexity_of_drawn_graph'])
    def test_nonterminating_arm_no_cc(self):
        g=self.graph();g.find(".//mxCell[@id='c4']").set('target','n4')
        self.assertIsNone(m.inspect('CFG',g,True)['cyclomatic_complexity_of_drawn_graph'])
    def test_wrapper_object(self):
        g=self.graph();root=g.find('root');cell=g.find(".//mxCell[@id='n1']")
        root.remove(cell);wrap=E.SubElement(root,'object',id='n1',label='1');cell.attrib.pop('id');wrap.append(cell)
        self.assertFalse(m.inspect('CFG',g,True)['errors'])
    def test_empty_document_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.drawio';p.write_text('<mxfile/>')
            with self.assertRaises(ValueError):m.models(p)

if __name__=='__main__':unittest.main()
