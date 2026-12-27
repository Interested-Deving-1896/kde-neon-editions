"""Unit tests for the disabled Calamares migration scaffold."""

import importlib.util
import pathlib
import sys
import types
import unittest


MODULE_PATH = (
    pathlib.Path(__file__).parents[1]
    / "calamares/modules/ultraswitchmigration/main.py"
)
SPEC = importlib.util.spec_from_file_location("ultraswitchmigration", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class CalamaresMigrationModuleTests(unittest.TestCase):
    def _run_with_config(self, configuration):
        messages = []
        fake = types.SimpleNamespace(
            job=types.SimpleNamespace(configuration=configuration),
            utils=types.SimpleNamespace(debug=messages.append),
        )
        previous = sys.modules.get("libcalamares")
        sys.modules["libcalamares"] = fake
        try:
            result = MODULE.run()
        finally:
            if previous is None:
                del sys.modules["libcalamares"]
            else:
                sys.modules["libcalamares"] = previous
        return result, messages

    def test_disabled_by_default_skips_without_side_effects(self):
        result, messages = self._run_with_config({"enabled": False})
        self.assertIsNone(result)
        self.assertEqual(len(messages), 1)
        self.assertIn("disabled", messages[0])

    def test_missing_enabled_flag_is_disabled(self):
        result, messages = self._run_with_config({})
        self.assertIsNone(result)
        self.assertIn("disabled", messages[0])

    def test_enabled_scaffold_fails_closed(self):
        result, _ = self._run_with_config({"enabled": True})
        self.assertIsInstance(result, tuple)
        self.assertIn("not implemented", result[0])
        self.assertIn("no data has been inspected or moved", result[1])

    def test_module_descriptor_declares_python_job(self):
        descriptor = MODULE_PATH.with_name("module.desc").read_text()
        self.assertIn("type: job", descriptor)
        self.assertIn("interface: python", descriptor)
        self.assertIn("script: main.py", descriptor)


if __name__ == "__main__":
    unittest.main()
