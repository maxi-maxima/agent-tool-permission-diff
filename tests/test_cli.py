import json
import subprocess
import sys
import tempfile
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

    def test_summary_outputs_machine_readable_counts_and_exit_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            old = tmp_path / "old.json"
            new = tmp_path / "new.json"
            old.write_text(json.dumps({"tools": [
                {"name": "reader", "permissions": ["read"]},
                {"name": "legacy", "permissions": ["read", "network"]},
            ]}), encoding="utf-8")
            new.write_text(json.dumps({"tools": [
                {"name": "reader", "permissions": ["read", "shell"]},
                {"name": "writer", "permissions": ["write_file"]},
            ]}), encoding="utf-8")

            proc = subprocess.run(
                ['python', '-m', 'agent_tool_permission_diff', str(old), str(new), '--summary'],
                cwd=ROOT,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                shell=False,
            )

        self.assertEqual(proc.stderr, "")
        self.assertEqual(proc.returncode, 2)
        summary = json.loads(proc.stdout)
        self.assertEqual(summary["changed_tools"], 3)
        self.assertEqual(summary["new_tools"], 1)
        self.assertEqual(summary["removed_tools"], 1)
        self.assertEqual(summary["tools_with_risky_additions"], 2)
        self.assertEqual(summary["risky_permissions_added"], ["shell", "write_file"])

if __name__ == "__main__":
    unittest.main()
