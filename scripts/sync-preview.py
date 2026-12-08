"""Sync the standalone preview and check the CSS token manifest."""
import argparse
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
css = (root / "styles/cat-theme.css").read_text()
manifest = json.loads((root / "styles/design-tokens.json").read_text())
prefix = manifest["cssPrefix"]
root_styles = css.split("}", 1)[0]
tokens = dict(re.findall(rf"--{prefix}-([\w-]+):\s*([^;]+);", root_styles))
if tokens != manifest["tokens"]:
    raise SystemExit("CSS custom properties differ from the JSON design tokens.")

preview = root / "examples/brand-preview.html"
original = preview.read_text()
updated, count = re.subn(
    r'(<style id="cat-theme">\n).*?(</style>)',
    lambda match: match[1] + css + match[2],
    original,
    flags=re.DOTALL,
)
if count != 1:
    raise SystemExit("Expected exactly one inline theme block in the preview.")

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
if parser.parse_args().check:
    if original != updated:
        raise SystemExit("Run scripts/sync-preview.py to refresh the inline theme.")
elif original != updated:
    preview.write_text(updated)
