import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


TOOL = Path(__file__).resolve().parents[1] / "tools" / "skid.py"


def run_tool(*args):
    return subprocess.run(
        [sys.executable, str(TOOL), *map(str, args)],
        capture_output=True,
        text=True,
        check=False,
    )


class SkidTests(unittest.TestCase):
    def test_skill_suite(self):
        result = run_tool("check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Verified 30 skill names", result.stdout)

    def test_binary_file_comparison(self):
        with TemporaryDirectory() as temporary:
            source = Path(temporary) / "source"
            target = Path(temporary) / "target"
            source.write_bytes(b"\x00\xff\n")
            target.write_bytes(source.read_bytes())
            self.assertEqual(run_tool("compare-files", source, target).returncode, 0)
            target.write_bytes(b"\x00\xff\r")
            result = run_tool("compare-files", source, target)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(json.loads(result.stdout)["match"])

    def compare(self, source, target, cases):
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "cases.json"
            path.write_text(json.dumps(cases), encoding="utf-8")
            return run_tool(
                "compare-cli", "--cases", path,
                "--source", json.dumps([sys.executable, "-c", source]),
                "--target", json.dumps([sys.executable, "-c", target]),
            )

    def test_cli_match_preserves_bytes_arguments_and_error_status(self):
        command = "import sys; sys.stdout.buffer.write(sys.stdin.buffer.read()); sys.exit(int(sys.argv[1]))"
        result = self.compare(command, command, [{"name": "error", "args": ["7"], "stdin": "olá\r\n"}])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["match"])

    def test_cli_mismatch_identifies_stdout_stderr_and_status(self):
        source = "import sys; print('A'); sys.stderr.write('B'); sys.exit(4)"
        target = "import sys; print('C'); sys.stderr.write('D'); sys.exit(5)"
        result = self.compare(source, target, [{"name": "different"}])
        self.assertEqual(result.returncode, 1)
        self.assertEqual(set(json.loads(result.stdout)["differences"]), {"stdout", "stderr", "exit_code"})

    def test_bad_cases_fail_before_launch(self):
        result = self.compare("raise AssertionError", "raise AssertionError", [{"name": "bad", "arg": "1"}])
        self.assertEqual(result.returncode, 2)
        self.assertIn("Each case accepts", result.stderr)


if __name__ == "__main__":
    unittest.main()
