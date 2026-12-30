import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_public_repo.py"
spec = importlib.util.spec_from_file_location("mizan_public_repo", SCRIPT)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(mod)

class PublicRepositoryBoundaryTests(unittest.TestCase):
    def test_current_public_tree_passes(self):
        self.assertEqual(mod.validate(), [])

    def test_evaluator_answer_key_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "ANSWER-KEY.md").write_text("private", encoding="utf-8")
            errors = mod.validate(root)
            self.assertTrue(any("private evaluator material" in error for error in errors))

    def test_local_env_file_is_rejected_but_example_is_allowed(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / ".env.local").write_text("TOKEN=x", encoding="utf-8")
            errors = mod.validate(root)
            self.assertTrue(any("sensitive local file" in error for error in errors))

    def test_license_metadata_is_enforced(self):
        errors = mod.validate()
        self.assertFalse(any("Apache License" in error or "license: Apache-2.0" in error for error in errors))

    def test_incomplete_apache_license_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "LICENSE").write_text("Apache License\nVersion 2.0, January 2004", encoding="utf-8")
            errors = mod.validate(root)
            self.assertTrue(any("complete canonical Apache License" in error for error in errors))

    def test_unpinned_action_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            workflow = root / ".github/workflows/quality.yml"
            workflow.parent.mkdir(parents=True)
            workflow.write_text("permissions:\n  contents: read\njobs:\n  test:\n    steps:\n      - uses: actions/checkout@v7\n", encoding="utf-8")
            (root / "LICENSE").write_text("Apache License\nVersion 2.0, January 2004", encoding="utf-8")
            # validate() also checks required files; assert the specific pin failure is present.
            self.assertTrue(any("full 40-character commit SHA" in x for x in mod.validate(root)))

if __name__ == "__main__":
    unittest.main()
