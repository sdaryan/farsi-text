"""Read-only checks for Persian plain text. Input: UTF-8 file or stdin."""
import argparse
import re
import sys
from pathlib import Path

LETTER = r'[آابتثجچحخدذرزژسشصضطظعغفقکگلمنوهیپ]'
CHECKS = (
    (re.compile(r'(?<=' + LETTER + r') +[،؛؟]'), 'فاصلهٔ پیش از نشانه را بررسی کنید.'),
    (re.compile(r'(?<=' + LETTER + r') {2,}(?=' + LETTER + r')'), 'آیا فاصلهٔ اضافه برای چیدمان لازم است؟'),
    (re.compile(r'\u200c{2,}'), 'دو نیم‌فاصله یا بیشتر پشت سر هم آمده است.'),
)


def findings(text):
    for row, line in enumerate(text.splitlines(), 1):
        hits = ((m.start() + 1, note) for pattern, note in CHECKS for m in pattern.finditer(line))
        for col, note in sorted(hits):
            yield f'{row}:{col} — {note}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', help='UTF-8 text file (default: stdin)')
    args = parser.parse_args()
    try:
        text = (Path(args.file).read_bytes() if args.file and args.file != '-' else sys.stdin.buffer.read()).decode('utf-8-sig')
    except (OSError, UnicodeError) as exc:
        parser.exit(2, f'{exc}\n')
    for item in findings(text):
        print(item)


if __name__ == '__main__':
    main()
