import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BDFS=ROOT/"bdfs-contract"
PROFILE=BDFS/"tests/fixtures/kde-neon-user-target-profile-v1.json"
SCHEMA=BDFS/"schemas/userspace-target-profile-v1.schema.json"

@unittest.skipUnless(BDFS.exists(), "BDFS contract checkout is supplied by the dedicated consumer workflow")
class BDFSKDENeonProfileTests(unittest.TestCase):
    def test_user_edition_keeps_ubuntu_base_and_unqualified_status(self):
        schema=json.loads(SCHEMA.read_text())
        profile=json.loads(PROFILE.read_text())
        from jsonschema import Draft202012Validator, FormatChecker
        validator=Draft202012Validator(schema,format_checker=FormatChecker())
        self.assertEqual([],list(validator.iter_errors(profile)))
        self.assertEqual("kde-neon",profile["distribution"])
        self.assertEqual("user",profile["edition"])
        self.assertEqual("ubuntu",profile["base_distribution"])
        self.assertEqual("noble",profile["base_release"])
        self.assertEqual("source-available-untested",profile["support"]["state"])

    def test_neon_release_name_is_not_used_as_ubuntu_base_release(self):
        profile=json.loads(PROFILE.read_text())
        self.assertNotEqual(profile["release"],profile["base_release"])

if __name__=="__main__":
    unittest.main()
