"""Offline tests for the KDE Neon MicroG companion profile."""
import importlib.util, unittest
from pathlib import Path
SCRIPT=Path(__file__).with_name("validate-profile.py")
SPEC=importlib.util.spec_from_file_location("validate_profile",SCRIPT)
MODULE=importlib.util.module_from_spec(SPEC); assert SPEC and SPEC.loader; SPEC.loader.exec_module(MODULE)
class ProfileTests(unittest.TestCase):
 def test_example_profile_is_valid(self):
  import yaml
  data=yaml.safe_load((Path(__file__).parent/"android-userspace.example.yaml").read_text(encoding="utf-8"))
  self.assertEqual(MODULE.validate(data),[])
 def test_profile_must_remain_disabled(self):
  import yaml
  data=yaml.safe_load((Path(__file__).parent/"android-userspace.example.yaml").read_text(encoding="utf-8")); data["enabled"]=True
  self.assertTrue(any("disabled" in error for error in MODULE.validate(data)))
if __name__=="__main__": unittest.main()
