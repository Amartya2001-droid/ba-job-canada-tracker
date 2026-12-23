import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("build_public_site", Path(__file__).resolve().parents[1] / "scripts/build_public_site.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class PublicArtifactTest(unittest.TestCase):
    def test_private_files_never_copied(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "input"
            root.mkdir()
            for name in (*module.ASSETS, "tracker/applications.csv", "tracker/networking.csv", ".env", "docs/resume.md"):
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("synthetic")
            output = Path(directory) / "site"
            module.build(root, output)
            files = {p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()}
            self.assertEqual(files, {*module.ASSETS, "index.html", ".nojekyll"})
            self.assertFalse((output / "tracker").exists())
            with self.assertRaises(FileExistsError):
                module.build(root, output)
