import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from check_site import check_site
class SiteChecks(unittest.TestCase):
    def fixture(self,root,body):
        (root/'index.html').write_text('<html lang="vi"><head><title>Test</title></head><body><h1>Test</h1>'+body+'</body></html>')
    def test_valid_anchor(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root,'<a href="#content">Content</a><section id="content"></section>');self.assertTrue(check_site(root)['passed'])
    def test_broken_asset(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root,'<img src="missing.png" alt="Diagram" width="20" height="20">');self.assertFalse(check_site(root)['passed'])
    def test_duplicate_ids(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root,'<p id="x"></p><p id="x"></p>');self.assertIn('index.html: Duplicate ID',check_site(root)['errors'])
    def test_escape_reference(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root,'<a href="../outside">Outside</a>');self.assertFalse(check_site(root)['passed'])
if __name__=='__main__':unittest.main()
