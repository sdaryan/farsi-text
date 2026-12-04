"""Produce a portable reading edition; verification scripts are not embedded."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = (root/'SKILL.md').read_text(encoding='utf8')
version = re.search(r'version: "([\d.]+)"', skill)[1]
parts = [f'# راهنمای تک‌فایلی farsi-text · {version}', 'در محیط بدون اجرای کد، قواعد را دستی بررسی کن؛ ادعای اجرای ابزار نکن.', skill.split('---', 2)[2].strip()]
for file in sorted((root/'references').glob('*.md')):
    parts.extend([f'## {file.name}', file.read_text(encoding='utf8')])
text = re.sub(r'\[([^\]]+)\]\((?:\./)?(?:references/)?([\w-]+\.md)\)', r'\1 (بخش `\2`)', '\n\n'.join(parts))
out = root/'universal'/'farsi-text.md'
out.parent.mkdir(exist_ok=True)
out.write_text(text+'\n', encoding='utf8')
