import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "skills/data-contract/scripts/check_samplesheet.py"
spec = importlib.util.spec_from_file_location("check_samplesheet", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

GOOD = "sample,condition,run\na1,ctl,r1\na2,ctl,r2\na3,ctl,r1\nb1,trt,r1\nb2,trt,r2\nb3,trt,r2\n"


class SamplesheetTest(unittest.TestCase):
    def run_sheet(self, text, *args):
        with tempfile.TemporaryDirectory() as tmp:
            sheet = Path(tmp) / "s.csv"
            sheet.write_text(text, encoding="utf-8")
            (Path(tmp) / "x.fq").write_text("reads")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = mod.main([str(sheet), "--base", tmp, *args])
            return code, out.getvalue()

    def test_balanced_design_passes(self):
        self.assertEqual(self.run_sheet(GOOD, "--batch", "run")[0], 0)

    def test_confounded_batch_fails(self):
        text = "sample,condition,run\na1,ctl,r1\na2,ctl,r1\na3,ctl,r1\nb1,trt,r2\nb2,trt,r2\nb3,trt,r2\n"
        code, out = self.run_sheet(text, "--batch", "run")
        self.assertEqual(code, 1)
        self.assertIn("confounded", out)

    def test_conditions_linked_through_a_third_are_estimable(self):
        text = "sample,condition,run\na1,A,r1\na2,A,r1\nb1,B,r1\nb2,B,r2\nc1,C,r2\nc2,C,r2\n"
        self.assertEqual(self.run_sheet(text, "--batch", "run")[0], 0)

    def test_technical_replicates_are_not_units(self):
        text = "sample,condition,donor\na1,ctl,d1\na2,ctl,d1\na3,ctl,d1\nb1,trt,d2\nb2,trt,d3\nb3,trt,d4\n"
        code, out = self.run_sheet(text, "--unit", "donor")
        self.assertEqual(code, 1)
        self.assertIn("'ctl' has 1 unit", out)

    def test_conflicting_condition_for_one_sample(self):
        code, out = self.run_sheet(GOOD + "a1,trt,r1\n")
        self.assertEqual(code, 1)
        self.assertIn("conflicting", out)

    def test_reused_and_absent_files(self):
        text = "sample,condition,fq\na1,ctl,x.fq\na2,ctl,x.fq\nb1,trt,gone.fq\nb2,trt,x.fq\n"
        code, out = self.run_sheet(text, "--files", "fq")
        self.assertEqual(code, 1)
        self.assertIn("listed 3 times", out)
        self.assertIn("not found: gone.fq", out)

    def test_missing_value_case_and_short_row(self):
        code, out = self.run_sheet(GOOD + "c1,CTL,\nc2,ctl\n", "--batch", "run")
        self.assertEqual(code, 1)
        for text in ("missing value in 'run'", "differ only by case", "wrong number of columns"):
            self.assertIn(text, out)

    def test_semicolon_sheet_is_read_with_warning(self):
        code, out = self.run_sheet(GOOD.replace(",", ";"))
        self.assertEqual(code, 0)
        self.assertIn("semicolon", out)

    def test_absent_column_is_unusable(self):
        self.assertEqual(self.run_sheet(GOOD, "--batch", "nope")[0], 2)


if __name__ == "__main__":
    unittest.main()
