# KPort crypto research curation boundary

KPort may expose curated educational/reference material from crypto-notes after provenance, licensing and technical review. KPort is a discovery and presentation layer, not a cryptographic runtime or package trust authority.

## Pinned source
- Commit/tree: a9d52cd52f439085d5bcb306a8c318cd258878e9
- The earlier recursive inventory recorded 54,740 entries (50,550 blobs; 4,190 trees; 535,256,474 aggregate blob bytes).
- The pinned `notes/` tree SHA `4ecb18cf25e7c2165de5a44781afb575aa3b4a35` contains 223 numbered topic directories. The former “sole substantive note” characterization is withdrawn. Detailed static soundness/generated-vector review so far focuses on `000001-threshold-ml-dsa`; the other topics have not received equivalent review depth.
- No source code or scripts were executed.



## Generated-vector provenance update

The canonical Framework audit independently verifies all 19 SHA-256 input digests recorded in the pinned threshold ML-DSA `cases.txt` header against upstream bytes at pinned NIST ACVP-Server, Wycheproof crate-source and RustCrypto `sha3` refs. This is static provenance correlation for the current small input set only; the generator was not run, and full-mode inputs, output semantics, legal rights and cryptographic security are not established. See [the canonical generated-vector provenance audit](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/blob/main/docs/crypto-notes/generated-vector-provenance-audit.md).

## Presentation policy
- Prefer source-linked research summaries with immutable commit/path references.
- Display artifact type, declared license, third-party caveats, review state and limitations.
- Distinguish research notes, specifications, test vectors, benchmarks, source code, generated data and executable tooling.
- Keep educational documentation separate from installable packages.
- Default-deny packaging or execution of code, scripts, benchmark harnesses, build tools and binaries.
- Do not label content production-ready, certified, secure or recommended for key handling.

The source README states MIT/CC0 dual licensing but excludes third-party material. File-level rights review is required before redistribution. Do not infer that vectors, standards excerpts, papers, dependencies or generated assets share the top-level license.

Any future package proposal requires an independently reviewed source manifest, reproducible build provenance, dependency/license review and explicit approval. No signing, wallet, custody, authentication, encryption or production crypto integration is proposed.

## Assurance labels shown to users

KPort must not display a single “verified” or “secure” badge for this corpus. The source's own soundness note distinguishes Lean-kernel theorems, paper arguments, tests, assumptions and trusted components. Its machine-code proofs cover four programs in two honest-majority Moulin forms on x86-64 and AArch64, not every design or crate. Rust refinement depends on translation tooling and stated laws; some laws are checked against code only by inspection. Timing for crates is tested rather than generally proved, and many bounds remain paper arguments.

If KPort later presents a claim, show its exact design/artifact scope, evidence kind, assumptions, trusted base, target architecture, limitations and independent review status. Mark unknown or unreviewed material as such. User-facing descriptions must also surface the research's operational caveats: nonce reuse, rollback/cloned state, fresh randomness, approvals, counters, erasure and committee binding. Do not promote executable code or imply production suitability.

## Provenance display contract

KPort should consume the canonical Framework provenance schema v1.0.0: [`crypto-research-artifact.schema.json`](https://github.com/Interested-Deving-1896/Agnostic-Unified-AI-Agent-Framework/blob/main/schemas/crypto-research-artifact.schema.json). User-facing metadata should distinguish declared license from license review status, artifact kind from package availability, and scoped evidence kind from independent review status. Structural schema validity must never be rendered as a “verified”, “secure” or production-ready badge.
