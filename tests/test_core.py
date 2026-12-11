import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import check_translation
class LocalizeMateTests(unittest.TestCase):
 def test_preserved_placeholders(self): self.assertTrue(check_translation("Hello {name}","Hola {name}")["passed"])
 def test_missing_placeholder(self): self.assertFalse(check_translation("Hello {name}","Hola")["passed"])
 def test_url_change_flagged(self): self.assertFalse(check_translation("Visit https://example.com","Visit https://other.example")["passed"])
