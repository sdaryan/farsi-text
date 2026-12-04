from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from check_output import check

CASES = (ROOT / 'references/output-cases.md').read_text(encoding='utf8')

def reference(case):
    section = CASES.split('## ' + case + ' —', 1)[1]
    return section.split('پاسخ معیار:', 1)[1].split('\n\nقبول:', 1)[0].strip()


class OutputChecks(unittest.TestCase):
    def test_references(self):
        for case in ('T1', 'T2', 'T3'):
            with self.subTest(case=case):
                self.assertEqual(check(case, reference(case)), [])

    def test_technical_constraints(self):
        good = reference('T1')
        for bad in (good.replace('Redis', 'ردیس'), good + ' واژه' * 81, good + '\n\nتوضیح'):
            self.assertTrue(check('T1', bad))

    def test_editor_body_and_report(self):
        good = reference('T2')
        for bad in ('در دنیای امروز، ' + good, good.split('\n')[0], 'متن\nگزارش: Cursor'):
            self.assertTrue(check('T2', bad))
        self.assertFalse(check('T2', good + ' عبارت «لازم به ذکر است» حذف شد.'))

    def test_format(self):
        good = reference('T3')
        for bad in ('# عنوان\n' + good, good.replace('\n\n-', '\n-'), good + '\n--------------', 'تنها یک نسخه'):
            self.assertTrue(check('T3', bad))
