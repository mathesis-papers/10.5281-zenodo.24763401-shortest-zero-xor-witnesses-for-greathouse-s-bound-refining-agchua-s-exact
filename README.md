# Shortest zero-XOR witnesses for Greathouse's bound: refining agchua's exact endpoints

**Authors:** Haobo Ma, Wenlin Zhang

For Charles R. Greathouse IV’s conjecture 3a(n) ≤ 5(n+1) in the Formula section of OEIS A359506, revision 16 (12 January 2023), we refine agchua’s exact endpoint formula by classifying the shortest sequences attaining a(n), the least zero-XOR endpoint of a strictly increasing sequence starting at n ≥ 0. Projecting onto the high binary digits gives the endpoints and the equality cases n = 3·2^s − 1 with s ≥ 0. At a positive starter there is a unique shortest triple if n+1 is a power of two; otherwise there are exactly 2^ν₂(n+1) shortest quadruples. The endpoint formula also gives gap recurrences, total witness counts and identities for related sequences.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24763402](https://doi.org/10.5281/zenodo.24763402)
- Concept DOI: [https://doi.org/10.5281/zenodo.24763401](https://doi.org/10.5281/zenodo.24763401)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [greathouse-a359506](https://mathesis-omega-research.apps.chrono-ai.fun/papers/greathouse-a359506?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Shortest zero-XOR witnesses for Greathouse's bound: refining agchua's exact endpoints. Mathesis, version 2. https://doi.org/10.5281/zenodo.24763402

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | No paper-level source link | No public receipt |
| Corollary (s2) | preparing | No paper-level source link | No public receipt |
| Corollary (s3) | preparing | No paper-level source link | No public receipt |
| Corollary (s4) | preparing | No paper-level source link | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
