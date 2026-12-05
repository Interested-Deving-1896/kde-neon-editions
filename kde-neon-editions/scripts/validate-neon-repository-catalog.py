#!/usr/bin/env python3
"""Validate catalog mappings against all maintained KDE Neon manifests."""
from pathlib import Path
import sys, yaml
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT.parent
CAT=ROOT/"repositories/apt-repositories.yml"
MANIFESTS={"user":BASE/"neon-user/manifests/user.yaml","testing":BASE/"neon-testing/manifests/testing.yaml","developer-stable":BASE/"neon-developer-stable/manifests/developer-stable.yaml","developer-unstable":BASE/"neon-developer-unstable/manifests/developer-unstable.yaml"}
def load(p):
    with p.open(encoding="utf-8") as f: v=yaml.safe_load(f)
    if not isinstance(v,dict): raise ValueError(f"{p}: expected mapping")
    return v
def main():
    c=load(CAT); rs=c.get("repositories",[])
    ids=[r.get("id") for r in rs]
    if c.get("schema_version")!=1 or c.get("catalog_id")!="kde-neon-apt-repositories": raise ValueError("invalid catalog identity")
    if len(ids)!=len(set(ids)): raise ValueError("duplicate repository IDs")
    byid={r["id"]:r for r in rs}; profiles=c.get("edition_profiles",{})
    if set(profiles)!=set(MANIFESTS): raise ValueError("catalog must map exactly four editions")
    for edition,path in MANIFESTS.items():
        m=load(path); p=profiles[edition]
        if (m.get("upstream_branch"),m.get("ubuntu_series"),m.get("neon_archive"))!=(p.get("upstream_branch"),p.get("ubuntu_series"),p.get("archive_uri")): raise ValueError(f"{edition}: catalog/profile drift")
        for rid in p.get("repository_ids",[]):
            if rid not in byid or edition not in byid[rid].get("editions",[]): raise ValueError(f"{edition}: invalid repository {rid}")
    for r in rs:
        if r.get("trust")!="unknown": raise ValueError(f"{r.get('id')}: trust cannot be elevated without signature verification")
        if r.get("optional") and r.get("enabled_by_default") is not False: raise ValueError(f"{r.get('id')}: optional source must be disabled")
    print(f"Validated {len(rs)} sources against {len(MANIFESTS)} edition manifests")
if __name__=="__main__":
    try: main()
    except (OSError,yaml.YAMLError,ValueError,KeyError,TypeError) as e: print(f"ERROR: {e}",file=sys.stderr); sys.exit(1)
