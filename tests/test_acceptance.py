"""Exact editorial acceptance tests through the public CLI, not an LLM benchmark."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

root = Path(__file__).resolve().parents[1]
cases = json.loads((root/'tests/acceptance-fa.json').read_text(encoding='utf8'))

class Acceptance(unittest.TestCase):
    def test_ten_texts(self):
        self.assertEqual(len(cases), 10)
        for name, source, expected in cases:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp)/'draft.txt'
                path.write_bytes(source.encode())
                lint = subprocess.run([sys.executable, str(root/'scripts/fa_lint.py'), '--check', str(path)], capture_output=True)
                self.assertIn(lint.returncode, (0, 1))
                self.assertIn(b' issues ==', lint.stderr)
                for text in [source, expected]:
                    p = subprocess.run([sys.executable, str(root/'scripts/persian_cleanup.py'), '--edit', '--json', text], capture_output=True, check=True)
                    self.assertEqual(json.loads(p.stdout)['output'], expected)
                self.assertEqual(path.read_bytes(), source.encode())
