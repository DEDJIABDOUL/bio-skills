import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "skills/bio-commit/scripts/check_staged.py"


class StagedTest(unittest.TestCase):
    def run_repo(self, files, *args, cwd="."):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True)
            for name, content in files.items():
                path = Path(tmp) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
            subprocess.run(["git", "-C", tmp, "add", "-A"], check=True, capture_output=True)
            done = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=Path(tmp) / cwd, capture_output=True, text=True)
            return done.returncode, done.stdout

    def test_code_is_clean(self):
        self.assertEqual(self.run_repo({"src/a b.py": b"print(1)\n"})[0], 0)

    def test_data_files_are_blocked(self):
        code, out = self.run_repo({"p1.vcf.gz": b"x", "raw/S1_R1.fastq.gz": b"x"})
        self.assertEqual(code, 1)
        self.assertIn("2 error(s)", out)

    def test_small_fixture_only_warns(self):
        code, out = self.run_repo({"tests/data/tiny.bam": b"x"})
        self.assertEqual(code, 0)
        self.assertIn("WARN", out)

    def test_large_file(self):
        self.assertEqual(self.run_repo({"big.tsv": b"0" * 2_000_000}, "--max-mb", "1")[0], 1)

    def test_secret(self):
        token = b"ghp_" + b"a" * 36
        code, out = self.run_repo({"conf.ini": b"token=" + token})
        self.assertEqual(code, 1)
        self.assertNotIn(token.decode(), out)

    def test_works_from_a_subfolder(self):
        self.assertEqual(self.run_repo({"sub/a.py": b"1", "x.bam": b"1"}, cwd="sub")[0], 1)


if __name__ == "__main__":
    unittest.main()
