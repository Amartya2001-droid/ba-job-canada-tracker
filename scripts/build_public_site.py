"""Publish only explicitly reviewed portfolio assets, never the tracking workspace."""
import argparse
from pathlib import Path
import shutil

ASSETS = (
    "reports/sqlite/wait_times_summary.csv",
    "reports/sqlite/province_facility_coverage.csv",
    "assets/screenshots/wait-times-dashboard-preview.svg",
    "assets/screenshots/access-coverage-dashboard-preview.svg",
)

HTML = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Healthcare Analytics Portfolio</title>
<main><h1>Healthcare Analytics Portfolio</h1>
<p>SQL and Power BI portfolio. Personal application tracking is not published.</p>
<h2>Wait times</h2><img alt="Wait time dashboard preview" width="600" src="assets/screenshots/wait-times-dashboard-preview.svg">
<p><a href="reports/sqlite/wait_times_summary.csv">Aggregate wait times data</a></p>
<h2>Healthcare access</h2><img alt="Facility access dashboard preview" width="600" src="assets/screenshots/access-coverage-dashboard-preview.svg">
<p><a href="reports/sqlite/province_facility_coverage.csv">Aggregate facility coverage data</a></p></main></html>"""

def build(root: Path, output: Path):
    # Require a clean directory: never deploy residual private files.
    output.mkdir(parents=True, exist_ok=False)
    for relative in ASSETS:
        source = root / relative
        if not source.is_file() or source.is_symlink() or root.resolve() not in source.resolve().parents:
            raise ValueError("Missing or unapproved portfolio asset: " + relative)
        target = output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    (output / "index.html").write_text(HTML, encoding="utf-8")
    # Preserve the previous showcase bookmark without copying the private UI.
    (output / "frontend").mkdir()
    (output / "frontend/index.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta http-equiv="refresh" content="0;url=../index.html">'
        '<title>Portfolio moved</title><p><a href="../index.html">Open the public portfolio</a></p></html>',
        encoding="utf-8",
    )
    (output / ".nojekyll").touch()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(Path(__file__).resolve().parents[1], args.output)
