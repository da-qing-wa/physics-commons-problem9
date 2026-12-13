# Physics Commons Problem 9 — stabilizer rank of many copies of the face magic state

Explicit stabilizer decompositions of |F⟩^{⊗m} (face state, Bloch vector (1,1,1)/√3) with 15 states at m = 10 and
24 states at m = 12. These are an **independent reproduction** of the counts χ₁₀ ≤ 15 and χ₁₂ ≤ 24 that, according
to the public Physics Commons problem page, Bevins (arXiv:2610.17500) reports. They were found without access to
Bevins' construction; see `submission/report.md` §6 and the commit times of `a27142c` and `d864bf1`.

| m | rank r_m (this work) | log₂(r_m)/m |
|---|---|---|
| 4 | 3 | 0.39624 (known: Labib–Russo identity, rediscovered) |
| 10 | 15 (reproduces reported count) | 0.39069 |
| 12 | 24 (reproduces reported count) | 0.38208 |

Best exponent γ = log₂(24)/12 = 0.382080 (official checker: valid, milestone L3). L4 (γ < 3/8) was not reached.
Also in the report: a proved lower bound 2N(n) ≥ 3N(n−1) for the cubature-rule class, and the conjecture that
N(2..6) = 3, 6, 9, 15, 24 continues Fibonacci-like (unproven).

* `submission/decompositions.json`, `submission/report.md` — the submission and the write-up (method, searches,
  reproduction, sources).
* `check_output.txt` — output of the official checker on `submission/`.
* `results/rules.json` — the cubature rules (points in Z₃ⁿ) that generate the decompositions.
* `code/` — all scripts (enumeration, MILP searches, converters, exact composition).
* `log.md` — chronological lab log (commands, numbers, failures).
* `trace/trajectory.md` — the AI agent trajectory.

Method in one line: |FF⟩ + iτ|F⊥F⊥⟩ (τ a cube root of unity) is a 2-qubit stabilizer state, so |F⟩^{⊗2n} is a
linear combination of products of these exactly when the weights form a "cubature rule" on μ₃ⁿ that kills all
nonconstant multilinear moments; small rules were found by symmetry-reduced mixed-integer programming.

Requirements: Python ≥ 3.10, numpy, scipy (HiGHS). The checker (`tests/check.py` of the OpenPhysics-Bench task
`rep-face-stabilizer-rank`) is not redistributed here.
