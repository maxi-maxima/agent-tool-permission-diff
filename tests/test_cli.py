import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class CliExampleTest(unittest.TestCase):
    def test_cli_example(self):
        proc = subprocess.run(['python', '-m', 'agent_tool_permission_diff', 'examples/old.json', 'examples/new.json'], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False)
        code = proc.returncode
        out = proc.stdout
        err = proc.stderr
        self.assertEqual(err, "")
        self.assertEqual(code, 2)
        self.assertIn("shell", out)
        self.assertIn("network", out)
        self.assertIn("publisher", out)

if __name__ == "__main__":
    unittest.main()
