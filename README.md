# Physics Commons Problem 9 — stabilizer rank of many copies of the face magic state

Explicit stabilizer decompositions of |F⟩^{⊗m} (face state, Bloch vector (1,1,1)/√3), built from "cubature rules"
on μ₃ⁿ, together with exact lower bounds inside that family. The work comes from two sessions.

| m | 4 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|
| r_m (this work) | 3 | 9 | 15 | 24 | 45 | 69 | 120 | 192 |
| log₂(r_m)/m | 0.39624 | 0.39624 | 0.39069 | 0.38208 | 0.39228 | 0.38178 | 0.38372 | **0.37925** |

**Official checker:** valid, milestone L3, best exponent log₂(192)/20 = 0.379248 (`check_output.txt`). L4
(γ < 3/8) was **not** reached.

**Relation to Bevins' counts.**
* χ₁₀ ≤ 15 and χ₁₂ ≤ 24 are an independent reproduction of counts reported by Bevins (arXiv:2610.17500), per the
  public problem page.
* 192 at m = 20 also coincides with his reported count.
* We never opened his paper; see `submission/report.md` §6.

**Proved, in the cubature family only (not bounds on χ itself).** Exact, computer-assisted:
* N(3) = 6, N(4) = 9;
* N(5) = 15, with the 15-point rule unique up to translations and coordinate permutations;
* N(6) = 24.

**Structure.** A 4-block construction explains 15, 24 and the rate 3/8. In the balanced 4-block family there is no
L4 for m ≤ 20; the only open case is N(7) ≤ 38.

## Contents
* `submission/decompositions.json` — entries m = 1, 2, 4, 8, 10, 12 (coefficients found by the checker) and
  m = 14, 16, 18, 20 (exact coefficients in Q(ζ₁₂)).
* `submission/report.md` — the combined report. `submission/report_session1.md` is the session-1 report, unchanged.
* `check_output.txt` — official checker verdict on `submission/`.
* `results/rules.json` (15- and 24-point rules), `results/new_rules.json` (m = 14–20 rules).
* `code/` — search, construction and conversion code (both sessions).
* `exact/` — the exact proof pipeline. `run_all.sh` reproduces every count in about 70 min on one core. A clean rerun from
  the packaged scripts gave identical counts, identical lists and matching SHA-256 hashes. The logs of the original runs are included.
* `verify/` — exact verification logs for the submitted coefficients.
* `runs/` (session 1) and `runs/session2/` — MILP logs, with bounds, and rule files.
* `log.md` — chronological lab logs of both sessions.
* `trace/trajectory_session1.md`, `trace/trajectory_session2.md` — redacted AI agent trajectories.

## Requirements
Python ≥ 3.10, numpy, scipy (HiGHS MILP); gcc for `exact/rankp.c`. The checker (`tests/check.py` of the
OpenPhysics-Bench task `rep-face-stabilizer-rank`) is not redistributed here.
