#!/usr/bin/env python3
"""Validate the optional KDE Neon MicroG Android companion profile."""
from __future__ import annotations
import sys
from pathlib import Path
import yaml

def validate(data):
 errors=[]
 if not isinstance(data,dict): return ["profile root must be a YAML mapping"]
 required={"schema_version","profile_id","profile_role","enabled","target","bdfs","kport","integration_gates"}
 if set(data)!=required: errors.append("profile keys must match the version 1.0 contract")
 if data.get("schema_version")!="1.0": errors.append("unsupported schema_version")
 if data.get("profile_role")!="android-userspace-companion": errors.append("profile_role must be android-userspace-companion")
 if data.get("enabled") is not False: errors.append("profile must remain disabled until all integration gates are met")
 target=data.get("target",{})
 if not isinstance(target,dict) or set(target)!={"target_id","android_api_level","rom_lineage","abi"}: errors.append("target must declare target_id, android_api_level, rom_lineage, and abi")
 else:
  if not isinstance(target["target_id"],str) or not target["target_id"]: errors.append("target_id is required")
  if isinstance(target["android_api_level"],bool) or not isinstance(target["android_api_level"],int) or target["android_api_level"]<1: errors.append("android_api_level must be positive")
  if target["rom_lineage"] not in {"aosp","lineageos","grapheneos","calyxos","other","unknown"}: errors.append("unsupported rom_lineage")
  if target["abi"] not in {"arm64-v8a","armeabi-v7a","x86_64","x86"}: errors.append("unsupported ABI")
 bdfs=data.get("bdfs",{})
 if not isinstance(bdfs,dict) or bdfs.get("namespace")!=f"var/lib/bdfs/namespaces/microg/{target.get('target_id','')}": errors.append("BDFS namespace must match target_id")
 if isinstance(bdfs,dict) and (bdfs.get("artifact_qualification_required")!="verified" or not bdfs.get("environment_engine") or not bdfs.get("userspace_engine")): errors.append("BDFS environment/userspace engine references and verified-artifact gate are required")
 kport=data.get("kport",{})
 if not isinstance(kport,dict) or kport.get("delivery_state")!="contract-only" or not isinstance(kport.get("package_set"),str): errors.append("KPort package-set reference must remain contract-only")
 gates=data.get("integration_gates")
 if not isinstance(gates,list) or len(gates)<5 or any(not isinstance(x,str) or not x for x in gates): errors.append("integration_gates must list all required handoff gates")
 return errors

def main():
 if len(sys.argv)!=2: print("usage: validate-profile.py PROFILE.yaml",file=sys.stderr); return 2
 try: data=yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8"))
 except (OSError,yaml.YAMLError) as exc: print(f"cannot read profile: {exc}",file=sys.stderr); return 1
 errors=validate(data)
 if errors:
  for error in errors: print(f"ERROR: {error}",file=sys.stderr)
  return 1
 print(f"MicroG companion profile valid (disabled): {data['profile_id']}"); return 0
if __name__=="__main__": raise SystemExit(main())
