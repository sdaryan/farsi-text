"""Check observable constraints only, for the T1–T3 prompts in output-cases.md."""
import argparse
from pathlib import Path
import re


def check(case, text):
    text = text.strip()
    errors = []
    if not text:
        return ['خروجی خالی است.']
    if case == 'T1':
        for name in ('TaskFlow', 'Redis', 'Docker', 'Linux'):
            if not re.search(r'\b' + name + r'\b', text):
                errors.append('نام فنی پیدا نشد: ' + name)
        if len(text.split()) > 80 or re.search(r'\n\s*\n', text):
            errors.append('یک پاراگراف با حداکثر ۸۰ واژه لازم است.')
    if case == 'T2':
        if 'Cursor' not in '\n'.join(text.splitlines()[:-1]):
            errors.append('نام Cursor در بدنه نیست.')
        if len([s for s in text.splitlines() if s.strip()]) < 2:
            errors.append('گزارش کوتاه را در سطری جدا بیاورید.')
    if case == 'T3':
        parts = text.split('\n\n--------------\n\n')
        if len(parts) != 2 or not all(p.strip() for p in parts) or len(re.findall(r'^-{3,}$', text, re.M)) != 1:
            errors.append('دو متن و یک خط جداکننده با فاصلهٔ خالی در دو طرف لازم است.')
        if re.search(r'^\s*#{1,6}\s|<h[1-6]\b|^=+$', text, re.M | re.I):
            errors.append('پیشنهادها نباید تیتر باشند.')
    body = '\n'.join(text.splitlines()[:-1]) if case == 'T2' else text
    if case in ('T1', 'T2') and any(s in body for s in ('در دنیای امروز', 'لازم به ذکر است', 'در نهایت می‌توان گفت')):
        errors.append('عبارت قالبی نمونه باقی مانده است.')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', choices=['T1', 'T2', 'T3'])
    parser.add_argument('file', type=Path)
    args = parser.parse_args()
    issues = check(args.case, args.file.read_text(encoding='utf8'))
    print('\n'.join(issues) if issues else 'قیدهای ماشینی بررسی‌شده برقرارند؛ بازبینی معنایی لازم است.')
    raise SystemExit(bool(issues))
