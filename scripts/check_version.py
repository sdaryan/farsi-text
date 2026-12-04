"""Check release metadata and documented package names locally."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', (root/'SKILL.md').read_text(encoding='utf8'), re.M)[1]
readme = (root/'README.md').read_text(encoding='utf8')
if any(token not in readme for token in (f'نسخهٔ `{version}`', f'farsi-text-v{version}.zip', f'farsi-text-github-v{version}.zip')):
    sys.exit('README and SKILL versions differ')
print(version)
