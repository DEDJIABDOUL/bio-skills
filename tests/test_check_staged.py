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

    def test_interval_bed_warns_but_plink_bed_is_blocked(self):
        code, out = self.run_repo({"assets/targets.bed": b"chr1\t0\t10\n"})
        self.assertEqual(code, 0)
        self.assertIn("WARN", out)
        self.assertEqual(self.run_repo({"cohort.bed": b"\x6c\x1b\x01\xff"})[0], 1)

    def test_identifying_columns_warn(self):
        code, out = self.run_repo({"meta.csv": b"sample,Date of birth,Last_name\nS1,x,y\n"})
        self.assertEqual(code, 0)
        self.assertIn("Date of birth, Last_name", out)

    def test_ordinary_tables_stay_silent(self):
        files = {"sheet.csv": b"sample,condition,file_name,gene_name\nS1,ctl,a,b\n", "counts.tsv": b"gene_id\tS1\n"}
        self.assertIn("0 warning(s)", self.run_repo(files)[1])

    def test_notebook_outputs_warn(self):
        full = b'{"cells": [{"cell_type": "code", "outputs": [{"text": "x"}]}]}'
        self.assertIn("WARN", self.run_repo({"a.ipynb": full})[1])
        self.assertIn("0 warning(s)", self.run_repo({"a.ipynb": b'{"cells": [{"outputs": []}]}'})[1])

    def test_omics_gitignore(self):
        rules = (SCRIPT.parents[1] / "omics.gitignore").read_bytes()
        names = {"raw/S1_R1.fastq.gz": b"x", "a.bam": b"x", "work/x.txt": b"x", "tests/data/tiny.bam": b"x", "main.nf": b"x"}
        out = self.run_repo({".gitignore": rules, **names})[1]
        self.assertIn("tests/data/tiny.bam", out)
        self.assertIn("3 staged file(s), 0 error(s)", out)

    def test_secret(self):
        token = b"ghp_" + b"a" * 36
        code, out = self.run_repo({"conf.ini": b"token=" + token})
        self.assertEqual(code, 1)
        self.assertNotIn(token.decode(), out)

    def test_works_from_a_subfolder(self):
        self.assertEqual(self.run_repo({"sub/a.py": b"1", "x.bam": b"1"}, cwd="sub")[0], 1)


if __name__ == "__main__":
    unittest.main()
