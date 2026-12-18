import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "skills/pipeline-monitoring/scripts/trace_report.py"
spec = importlib.util.spec_from_file_location("trace_report", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

HEAD = "task_id\thash\tname\tstatus\texit\trealtime\tmemory\tpeak_rss\n"
OK = "1\taa/11\tALIGN (S1)\tCOMPLETED\t0\t1h 2m 3s\t4 GB\t3 GB\n"


class TraceTest(unittest.TestCase):
    def run_trace(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trace.txt"
            path.write_text(text, encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = mod.main([str(path)])
            return code, out.getvalue()

    def test_units(self):
        self.assertEqual(mod.seconds("1h 2m 3s"), 3723)
        self.assertEqual(mod.seconds("250ms"), 0.25)
        self.assertIsNone(mod.seconds("-"))
        self.assertEqual(mod.size("1.5 GB"), 1.5 * 1024**3)
        self.assertIsNone(mod.size("-"))

    def test_summary(self):
        code, out = self.run_trace(HEAD + OK)
        self.assertEqual(code, 0)
        self.assertIn("ALIGN | 1 | 1h02m03s | 1h02m03s | 3.00 GB (75%)", out)

    def test_retry_that_succeeds_is_resolved(self):
        code, out = self.run_trace(HEAD + OK.replace("COMPLETED\t0", "FAILED\t137") + OK)
        self.assertEqual(code, 0)
        self.assertIn("ALIGN x1", out)

    def test_unresolved_failure_listed_once(self):
        fail = OK.replace("COMPLETED\t0", "FAILED\t137")
        code, out = self.run_trace(HEAD + fail + fail)
        self.assertEqual(code, 1)
        self.assertIn("unresolved failures: 1", out)
        self.assertIn("exit=137", out)

    def test_half_written_line_is_ignored(self):
        self.assertEqual(self.run_trace(HEAD + OK + "2\tbb/22\tALI")[0], 0)

    def test_not_a_trace(self):
        self.assertEqual(self.run_trace("a\tb\n1\t2\n")[0], 2)


if __name__ == "__main__":
    unittest.main()
