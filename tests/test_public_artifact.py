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
            for name in (*module.ASSETS, "tracker/applications.csv", "tracker/networking.csv", ".env", "docs/resume.md", "frontend/app.js", "frontend/styles.css", "reports/portfolio/portfolio_snapshot.json"):
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("synthetic")
            output = Path(directory) / "site"
            module.build(root, output)
            files = {p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()}
            self.assertEqual(files, {*module.ASSETS, "index.html", "frontend/index.html", ".nojekyll"})
            self.assertFalse((output / "tracker").exists())
            self.assertIn("url=../index.html", (output / "frontend/index.html").read_text())
            # Exercise only the generated local synthetic artifact; never fetch live tracker data.
            from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
            from functools import partial
            from threading import Thread
            from urllib.request import Request, urlopen
            from urllib.error import HTTPError
            server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(output)))
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                base = f"http://127.0.0.1:{server.server_port}"
                for path in ("/", "/frontend/index.html"):
                    with urlopen(Request(base+path, method="HEAD")) as response:
                        self.assertEqual(response.status, 200)
                for path in ("/tracker/applications.csv", "/tracker/networking.csv", "/frontend/app.js",
                             "/frontend/styles.css", "/reports/portfolio/portfolio_snapshot.json", "/.env", "/docs/resume.md"):
                    with self.assertRaises(HTTPError) as error:
                        urlopen(Request(base+path, method="HEAD"))
                    self.assertEqual(error.exception.code, 404)
            finally:
                server.shutdown()
                server.server_close()
                thread.join()
            with self.assertRaises(FileExistsError):
                module.build(root, output)
