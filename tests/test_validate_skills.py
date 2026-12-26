import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from validate_skills import validate

class TestSkills(unittest.TestCase):
    def test_repository_skills_are_valid(self):
        root = Path(__file__).resolve().parent.parent
        self.assertEqual(validate(root), [])

if __name__ == "__main__":
    unittest.main()
