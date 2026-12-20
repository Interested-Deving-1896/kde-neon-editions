import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "kde-neon-editions" / "meta-mirror" / "bdfs-rust-git-source-plan.schema.json"
DOC_PATH = ROOT / "kde-neon-editions" / "meta-mirror" / "bdfs-rust-git-source-pipeline.md"

class KPortBdfsRustGitSourceContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))

    def test_schema_is_closed_and_plan_only(self):
        self.assertEqual(self.schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertFalse(self.schema["additionalProperties"])
        self.assertIn("bdfs_snapshot", self.schema["required"])
        self.assertEqual(self.schema["properties"]["status"]["const"], "plan_only")

    def test_requires_exact_fsa_and_bdfs_lineage(self):
        props = self.schema["properties"]
        self.assertEqual(props["fsa_evidence"]["properties"]["format"]["const"], "fsa-rust-git-source-v1")
        self.assertEqual(props["fsa_evidence"]["properties"]["execution_mode"]["const"], "live")
        self.assertEqual(props["bdfs_snapshot"]["properties"]["backend"]["const"], "integrations/btr-fs-git")
        self.assertEqual(props["bdfs_snapshot"]["properties"]["operation"]["const"], "local_commit")
        self.assertEqual(props["bdfs_snapshot"]["properties"]["status"]["const"], "plan_only")

    def test_execution_and_kport_activation_are_disabled(self):
        execution = self.schema["properties"]["execution"]["properties"]
        for key in ("executed", "filesystem_write", "namespace_ingest", "package_publish", "repository_activation"):
            self.assertIs(execution[key]["const"], False)
        consumer = self.schema["properties"]["kport_consumer"]["properties"]
        self.assertIs(consumer["package_build_enabled"]["const"], False)
        self.assertIs(consumer["discover_registration_enabled"]["const"], False)

    def test_document_explains_plan_only_boundary(self):
        doc = DOC_PATH.read_text(encoding="utf-8")
        self.assertIn("plan-only handoff contract", doc)
        self.assertIn("not a completed snapshot", doc)
        self.assertIn("independently validate package recipe", doc)

if __name__ == "__main__":
    unittest.main()
