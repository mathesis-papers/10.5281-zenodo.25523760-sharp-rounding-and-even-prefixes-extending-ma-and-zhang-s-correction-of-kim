# Sharp rounding and even prefixes extending Ma and Zhang's correction of Kim and Stolarsky's three-prefix conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We extend Ma and Zhang’s correction (23 November 2026, Theorem 1, doi:10.5281/zenodo.24485545) of Kim and Stolarsky’s continued fraction conjecture (Integers 26, A98, Remark 3, p. 6) by bounding complete quotients on both sides of four. For the third odd polynomial the fourth digit is floor((6m+128)/35) for every multiple of four above 40,736, and the bound is sharp. For 4 | m and m ≥ 10^6, reflection gives explicit prefixes for both even cubic terms.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25523761](https://doi.org/10.5281/zenodo.25523761)
- Concept DOI: [https://doi.org/10.5281/zenodo.25523760](https://doi.org/10.5281/zenodo.25523760)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [kim-stolarsky-eventual-q-prefix-conjecture](https://mathesis-omega-research.apps.chrono-ai.fun/papers/kim-stolarsky-eventual-q-prefix-conjecture?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp rounding and even prefixes extending Ma and Zhang's correction of Kim and Stolarsky's three-prefix conjecture. Mathesis, version 3. https://doi.org/10.5281/zenodo.25523761

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/421806efbc64ae57be75f35f051c07e8327d8b36/D5/S1/Depth/ContinuedFractions/KimStolarskyQPrefixRefutation.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/421806efbc64ae57be75f35f051c07e8327d8b36/D5/S1/Depth/ContinuedFractions/KimStolarskyQPrefixRefutation.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/421806efbc64ae57be75f35f051c07e8327d8b36/D5/S1/Depth/ContinuedFractions/KimStolarskyQPrefixRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
