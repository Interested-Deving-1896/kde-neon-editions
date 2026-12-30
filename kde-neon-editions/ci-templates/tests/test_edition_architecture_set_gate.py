"""Adversarial tests for aggregate KDE Neon architecture evidence."""
import importlib.util
import unittest
from pathlib import Path
SCRIPT=Path(__file__).parents[1]/"scripts"/"edition-architecture-set-gate.py"
SPEC=importlib.util.spec_from_file_location("edition_architecture_set_gate",SCRIPT)
MODULE=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(MODULE)
qualify=MODULE.qualify_edition_architecture_set
def observation(arch,evidence):
    return {"architecture":arch,"qualified":True,"edition_ready":False,"evidence_id":evidence,
            "metadata_digest":"sha256:"+("a" if arch=="amd64" else "b")*64,
            "neon_channel":"user","ubuntu_base":"noble","suite":"noble","component":"main","snapshot_identity":"neon-user-noble-s1"}
class EditionArchitectureSetGateTests(unittest.TestCase):
    def check(self,items,expected=("amd64","arm64")): return qualify(items,expected_architectures=list(expected))
    def test_complete_set_qualifies_but_does_not_activate(self):
        r=self.check([observation("amd64","e1"),observation("arm64","e2")]); self.assertTrue(r["aggregate_qualified"]); self.assertFalse(r["edition_activation_authorized"])
    def test_missing_architecture_fails(self): self.assertFalse(self.check([observation("amd64","e1")])["aggregate_qualified"])
    def test_extra_architecture_fails(self): self.assertFalse(self.check([observation("amd64","e1"),observation("arm64","e2"),observation("i386","e3")])["aggregate_qualified"])
    def test_duplicate_architecture_fails(self): self.assertFalse(self.check([observation("amd64","e1"),observation("amd64","e2"),observation("arm64","e3")])["aggregate_qualified"])
    def test_unqualified_architecture_fails(self):
        x=observation("arm64","e2"); x["qualified"]=False; self.assertFalse(self.check([observation("amd64","e1"),x])["aggregate_qualified"])
    def test_per_arch_readiness_claim_fails(self):
        x=observation("arm64","e2"); x["edition_ready"]=True; self.assertFalse(self.check([observation("amd64","e1"),x])["aggregate_qualified"])
    def test_mixed_snapshot_fails(self):
        x=observation("arm64","e2"); x["snapshot_identity"]="other"; self.assertFalse(self.check([observation("amd64","e1"),x])["aggregate_qualified"])
    def test_mixed_channel_fails(self):
        x=observation("arm64","e2"); x["neon_channel"]="testing"; self.assertFalse(self.check([observation("amd64","e1"),x])["aggregate_qualified"])
    def test_empty_expected_set_fails(self): self.assertFalse(qualify([],expected_architectures=[])["aggregate_qualified"])
    def test_duplicate_expected_architecture_fails(self): self.assertFalse(qualify([],expected_architectures=["amd64","amd64"])["aggregate_qualified"])
    def test_missing_evidence_id_fails(self):
        x=observation("arm64","e2"); x["evidence_id"]=""; self.assertFalse(self.check([observation("amd64","e1"),x])["aggregate_qualified"])
    def test_non_list_fails(self): self.assertFalse(self.check({})["aggregate_qualified"])
if __name__ == "__main__": unittest.main()
