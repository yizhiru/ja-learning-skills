import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / 'skills' / 'biaori-grammar'
SCRIPT = SKILL / 'scripts' / 'lookup.py'


def lookup(*args, script=SCRIPT):
    return subprocess.run(
        [sys.executable, str(script), *args], capture_output=True, text=True
    )


class BiaoriLookupTests(unittest.TestCase):
    def test_grammar_candidates(self):
        for query, expected in [
            ('食べなきゃ', 'E1-P244-B13'),
            ('宿題をしなくちゃ。', 'E1-P244-B13'),
            ('雨が降らなきゃ、ハイキングに行きましょう', 'E2-P159-B11'),
            ('そうです 传闻', 'E2-P098-B02'),
            ('そうです 样态', 'E2-P114-B11'),
        ]:
            with self.subTest(query=query):
                result = lookup(query, '--limit', '1')
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(result.stdout.startswith(f'【{expected}】'), result.stdout)

    def test_sidebar_is_absent_from_search_and_retrieval(self):
        result = lookup('デシリットル')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('没有匹配候选', result.stdout)
        result = lookup('--id', 'E2-P098-B02')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('原书第82页｜PDF第98页', result.stdout)
        self.assertIn('传闻', result.stdout)
        self.assertNotIn('デシリットル', result.stdout)
        result = lookup('パソコン')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('出处｜', result.stdout)

    def test_missing_volumes_stop_both_search_and_retrieval(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            script = root / 'scripts' / SCRIPT.name
            script.parent.mkdir()
            shutil.copyfile(SCRIPT, script)
            missing_all = lookup('そうです', script=script)
            self.assertNotEqual(missing_all.returncode, 0)
            for volume in ('初级上', '初级下', '中级上', '中级下'):
                self.assertIn(volume + '.txt', missing_all.stderr)

            refs = root / 'references'
            shutil.copytree(SKILL / 'references', refs)
            (refs / '中级上.txt').unlink()
            for args in [('そうです',), ('--id', 'E2-P098-B02')]:
                result = lookup(*args, script=script)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('中级上.txt', result.stderr)
                self.assertEqual(result.stdout, '')
