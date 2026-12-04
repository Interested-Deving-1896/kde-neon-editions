import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "deploy" / "generate-aie-target.py"
SPEC = importlib.util.spec_from_file_location("generate_aie_target", MODULE_PATH)
GENERATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GENERATOR)


class AieTargetGenerationTests(unittest.TestCase):
    def setUp(self):
        self.args = ("user", "noble", "24.04", "a" * 40, "sha256:" + "b" * 64)

    def test_generates_vm_target_for_current_iso_build(self):
        target = GENERATOR.build_target(*self.args)
        self.assertEqual(target["execution_mode"], "virtual_machine")
        self.assertEqual(target["architecture"], "x86_64")
        self.assertEqual(target["userspace"]["id"], "ubuntu-noble")
        self.assertEqual(target["required_capabilities"], ["chroot", "live-build", "loop_devices"])
        self.assertEqual(target["resources"], {"cpu": 4, "memory_mib": 8192, "disk_gib": 40})

    def test_supports_all_declared_kde_neon_editions(self):
        for edition in GENERATOR.EDITIONS:
            with self.subTest(edition=edition):
                target = GENERATOR.build_target(edition, *self.args[1:])
                self.assertEqual(target["target_id"], f"kde-neon-{edition}-noble-amd64")

    def test_rejects_unknown_edition(self):
        with self.assertRaises(ValueError):
            GENERATOR.build_target("gentoo", *self.args[1:])

    def test_rejects_branch_name_as_source_revision(self):
        args = (*self.args[:3], "main", self.args[4])
        with self.assertRaises(ValueError):
            GENERATOR.build_target(*args)

    def test_rejects_malformed_source_digest(self):
        args = (*self.args[:4], "sha256:placeholder")
        with self.assertRaises(ValueError):
            GENERATOR.build_target(*args)


if __name__ == "__main__":
    unittest.main()
