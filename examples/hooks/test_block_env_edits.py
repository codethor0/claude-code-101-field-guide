import io
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import block_env_edits as hook  # noqa: E402


def run(payload):
    stderr = io.StringIO()
    code = hook.main(stdin=io.StringIO(payload), stderr=stderr)
    return code, stderr.getvalue()


def event(tool, path=None):
    tool_input = {} if path is None else {"file_path": path}
    return json.dumps({"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": tool_input})


class BlockEnvEditsTest(unittest.TestCase):
    def test_allows_normal_edit(self):
        self.assertEqual(run(event("Edit", "/work/loans/fees.py")), (0, ""))

    def test_blocks_env_file(self):
        code, message = run(event("Write", "/work/.env"))
        self.assertEqual(code, 2)
        self.assertIn(".env", message)

    def test_blocks_env_variant(self):
        self.assertEqual(run(event("Edit", "/work/config/.env.production"))[0], 2)

    def test_blocks_env_in_any_case(self):
        self.assertEqual(run(event("Write", "/work/.ENV"))[0], 2)
        self.assertEqual(run(event("Edit", "/work/.Env.Local"))[0], 2)

    def test_blocks_unexpected_tool_name_type(self):
        payload = json.dumps({"tool_name": ["Edit"], "tool_input": {"file_path": "/work/.env"}})
        self.assertEqual(run(payload)[0], 2)

    def test_blocks_non_string_path(self):
        payload = json.dumps({"tool_name": "Edit", "tool_input": {"file_path": 42}})
        self.assertEqual(run(payload)[0], 2)

    def test_does_not_block_similar_names(self):
        self.assertEqual(run(event("Edit", "/work/docs/env.md"))[0], 0)
        self.assertEqual(run(event("Edit", "/work/.environment"))[0], 0)

    def test_ignores_other_tools(self):
        self.assertEqual(run(event("Read", "/work/.env")), (0, ""))

    def test_blocks_malformed_json(self):
        self.assertEqual(run("{not json")[0], 2)

    def test_blocks_non_object_json(self):
        self.assertEqual(run("[]")[0], 2)

    def test_blocks_missing_path(self):
        self.assertEqual(run(event("Write"))[0], 2)

    def test_runs_as_a_script(self):
        result = subprocess.run(
            [sys.executable, str(HERE / "block_env_edits.py")],
            input=event("Write", "/work/.env"),
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Blocked", result.stderr)


class SettingsExampleTest(unittest.TestCase):
    def test_settings_example_is_valid_and_wired_to_the_script(self):
        settings = json.loads((HERE / "settings.example.json").read_text())
        handler = settings["hooks"]["PreToolUse"][0]
        self.assertEqual(handler["matcher"], "Write|Edit")
        self.assertIn("block_env_edits.py", handler["hooks"][0]["command"])
        self.assertIn("Read(**/.env)", settings["permissions"]["deny"])


if __name__ == "__main__":
    unittest.main()
