"""Fails when a local href or src in an HTML page points to no file. Run from the site root."""
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
bad = []
for page in sorted(root.rglob("*.html")):
    for target in re.findall(r'(?:href|src)="([^"#?]+)', page.read_text(encoding="utf-8")):
        if re.match(r"[a-z]+:", target):
            continue
        # The site is served under /human-error/.
        if target.startswith("/human-error/"):
            path = root / target[len("/human-error/"):]
        else:
            path = page.parent / target
        if path.is_dir():
            path = path / "index.html"
        if not path.is_file():
            bad.append(f"{page.relative_to(root)}: {target}")
print("\n".join(bad) or f"links ok in {len(list(root.rglob('*.html')))} pages")
sys.exit(1 if bad else 0)
