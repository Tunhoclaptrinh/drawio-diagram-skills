import unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from inspect_drawio import models,inspect
class StructureTests(unittest.TestCase):
    def fixture(self):return models(ROOT/"assets/examples.drawio")[0][1]
    def test_all_examples_connected(self):
        pages=models(ROOT/"assets/examples.drawio")
        self.assertEqual(len(pages),2)
        for name,model in pages:
            report=inspect(name,model)
            self.assertFalse(report['errors']);self.assertFalse(report['warnings'])
    def test_dangling_reference_rejected(self):
        model=self.fixture();model.find(".//mxCell[@edge='1']").set('target','missing')
        self.assertTrue(inspect('fixture',model)['errors'])
    def test_missing_parent_rejected(self):
        model=self.fixture();model.find(".//mxCell[@vertex='1']").set('parent','missing')
        self.assertTrue(inspect('fixture',model)['errors'])
    def test_duplicate_id_rejected(self):
        model=self.fixture();model.find(".//mxCell[@vertex='1']").set('id','0')
        self.assertTrue(inspect('fixture',model)['errors'])
if __name__=='__main__':unittest.main()
