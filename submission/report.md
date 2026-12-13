# Problem 9 — stabilizer rank of many copies of the face state: combined report (two sessions)

This report combines two working sessions on Physics Commons Problem 9 (`rep-face-stabilizer-rank`):
* **session 1** (2026-12-12/13): the L3 reproduction. Its full report is kept unchanged as
  `submission/report_session1.md`;
* **session 2** (2026-12-13): an L4 attempt, new entries at m = 14–20, exact lower-bound proofs and a structural
  analysis.

The submission file is `submission/decompositions.json`. The official checker verdict is in `check_output.txt`.

## 0. Summary

| m | r (this work) | log₂ r / m | L4 cap (r < 2^{3m/8}) | how | coefficients |
|---|---|---|---|---|---|
| 1, 2, 4, 8 | 2, 2, 3, 9 | 1, 0.5, 0.39624, 0.39624 | – | session 1 | found by the checker |
| 10 | 15 | 0.39069 | 13 | session 1 (15-point cubature rule) | found by the checker |
| 12 | 24 | 0.38208 | 22 | session 1 (24-point rule) | found by the checker |
| 14 | 45 | 0.39228 | 38 | session 2 (twisted 4-block class); equals the product 15 × 3 | exact, submitted |
| 16 | **69** | 0.38178 | 63 | session 2 (Q4 × Q4 block class) | exact, submitted |
| 18 | **120** | 0.38372 | 107 | session 2 (Q4² × Z3 block class) | exact, submitted |
| 20 | **192** | **0.37925** | 181 | session 2 (derived 4-block extension of the 24-rule) | exact, submitted |

**Official checker** (`tests/check.py`, run as `python3 -I check.py /abs/path/submission`): valid, level A, milestone
**L3**, score 33.0, best exponent log₂(192)/20 = 0.379248125. Full line in `check_output.txt`.

**What is claimed.**
1. *Independent reproduction* of χ₁₀ ≤ 15 and χ₁₂ ≤ 24 (session 1, §1 here and report_session1.md §2–2b).
   These coincide with counts reported by Bevins (arXiv:2610.17500).
2. *Checker-verified decompositions* at m = 14, 16, 18, 20 with 45, 69, 120, 192 states (§2).
   * **192 at m = 20 coincides with the count χ₂₀ ≤ 192 that Bevins reports.** It is our own construction
     (Bevins' paper was not opened); we do not know whether it agrees with his.
   * 45 at m = 14 is nothing new: it equals the product χ₁₀ · χ₄ ≤ 15 · 3.
   * 69 (m=16) and 120 (m=18) are below every product of the smaller entries (72 = 24·3, and 135 = 15·9 or 45·3).
     They are not listed on the problem page; we do not know whether they appear elsewhere. No record is claimed.
3. *Exact, computer-assisted lower bounds* in the cubature-rule family (§3): N(3) = 6, N(4) = 9, **N(5) = 15**
   with the 15-point rule unique up to translations and coordinate permutations, and **N(6) = 24**.
   These are statements about the cubature family only, **not lower bounds on χ itself**.
4. *Structure and a no-L4 statement for m ≤ 20 in the block families* (§4).
   * The 15- and 24-point rules, and the rate 3/8, come from one "4-block" construction.
   * In the block families, L4 at m ≤ 20 is impossible except through one open case: a 7-coordinate rule with
     ≤ 38 points (N(7) ≤ 38), which would itself be L4 at m = 14 and would have to lie outside the balanced 4-block family.

**L4 (γ < 3/8) was not reached.**

## 1. Reduction (session 1)

|FF⟩ + iτ|F⊥F⊥⟩ (τ³ = 1) is a 2-qubit stabilizer state. Hence |F⟩^{⊗2n} = Σ_τ c_τ ⊗_p (|FF⟩ + iτ_p|F⊥F⊥⟩)
exactly when the weights c on μ₃ⁿ ≅ Z₃ⁿ satisfy Σ c_τ τ^S = 0 for all nonempty S ⊆ [n] and Σ c ≠ 0 (a "cubature
rule"). So χ(F^{⊗2n}) ≤ N(n), the least support of a rule. Details, the 15- and 24-point rules and the session-1
searches are in report_session1.md §1–§5.

* **Slice identity.** Slicing a rule along one coordinate gives slices g_t = 1/3 + ω^t h.
* **Slice inequality** (proved in session 1). Any two slices combine to a rule on n−1 coordinates, so
  2N(n) ≥ 3N(n−1).
* **Box version** (session 2). Exclude one value in each of k coordinates. The points of the rule in the remaining
  2^k-box project onto a rule on the other n−k coordinates, so the box contains ≥ N(n−k) points.

## 2. New entries m = 14, 16, 18, 20 (session 2)

All four come from rules with a **4-block**. On four coordinates the points lie in Q4 = the 21 points of Z₃⁴ with a
nontrivial stabiliser in V4 = {id, (01)(23), (02)(13), (03)(12)}, i.e. the union of the three planes
{x_i = x_j, x_k = x_l}. The rules were found by symmetry-reduced MILPs (HiGHS through scipy) and by an explicit
construction.

| m | rule | found by | reproduce (in `code/`) |
|---|---|---|---|
| 14 | 45 points on Q4 × Z₃³ | V4 + 3-cycle (0,2,3,1) twisted by translation 2 on coordinates 0–4; 45 is optimal in this class (MILP, 162 s) | `python3 q3.py 1 3 none t2222200 300` |
| 16 | 69 points on Q4 × Q4 | V4 × V4, block swap, simultaneous twisted 3-cycle with translation 2⁸; optimal in this class (MILP, 0.1 s) | `python3 qq.py 0 1 tAB:22222222 150` |
| 18 | 120 points on Q4 × Q4 × Z₃ | same with translation (2⁸, 0); optimal in this class (MILP, 125 s) | `python3 qq.py 1 1 tAB:222222220 600` |
| 20 | 192 points on Z₃¹⁰ | derived 4-block extension of the 24-point rule (§4), symmetry t = 2e₆, δ = 2 | `python3 ext8.py ../results/rules.json 12 10 id 0 out.json key` |

* "Optimal in this class" is a MILP statement inside the stated symmetry class, with the MILP's coefficient box. It
  is not a statement about all rules.
* Rules: `results/new_rules.json` (points; weights follow by least squares).
* Exact coefficients in Q(ζ₁₂): computed with `code/exact_coeffs.py`, which uses the checker's own modular solver,
  and verified exactly (`verify/exact.log`, `verify/exact20.log`; the m = 20 solve takes 985 s and ~9.4 GB RAM).
* The 69-point rule has a weight-preserving automorphism group of order 32 (`code/autgrp.py`).
* Normalised weights 3^{n/2} c:
  * 45 and 69: only 1 and √3 times 12th roots of unity, as for the 15- and 24-point rules;
  * 192: moduli 1, √3, 3;
  * 120: moduli 1, √3, √7, with some phases that are not multiples of π/6.

## 3. Exact lower bounds in the cubature family (session 2, `exact/`)

**Method** (no MILP, no bound on coefficients; everything is reproducible with `exact/run_all.sh`, about 70 min on
one core; a clean rerun from the packaged scripts reproduced every count and file hash):
* **Rejection.** A support S carries no rule iff the target moment vector e lies outside span(A_S). This is
  certified when rank([A_S | e]) = |S| + 1 over F_p, with p = 2³¹ − 1 and ω ↦ 7^{(p−1)/3}: full rank mod p implies
  full rank over Q(ω) (`rankp.c`).
* **Survivors.** Every set the modular test does not reject is decided by exact Gaussian elimination over Q(ω)
  with rational arithmetic (`qw.py`).
* **Candidate generation.** For a minimal rule, two slices whose sizes add up to N(n−1) project to a disjoint
  N(n−1)-rule. When they add up to N(n−1)+1, they give an N(n−1)-rule with one shared point, or (if disjoint) an
  (N(n−1)+1)-point rule with all weights nonzero.
* **Symmetry reduction** (n = 5, 6) uses translations × coordinate permutations. These fix the slice coordinate
  when they act on the other coordinates.

| step | result (exact) | script / log |
|---|---|---|
| n = 3, all sets of ≤ 5 points | no rule ⇒ **N(3) = 6**; exactly 837 6-point rules | `stage3.py` |
| n = 3, 7-point sets | 17,496 carry a rule with all weights nonzero | `stage3b.py` |
| n = 4 | exactly **675** 9-point rules (4 orbits); 204,363 10-point rules with all weights nonzero (153 orbits) | `stage4.py`, `stage4b.py` |
| n = 5, 14 points | 9,720 possible slice configurations, all rejected ⇒ **N(5) = 15** | `stage5.py` |
| n = 5, 15 points | 542,478 candidates, 12 survive mod p, **one class** up to translations × S₅, which contains the known 15-point rule | `stage5c.py` |
| n = 6, 23 points | N(5) = 15 forces slices (8,8,7) in every coordinate; 72 placements (6 distinct sets), all rejected ⇒ **N(6) = 24** | `stage6b.py`, `stage6b_nofilter.py` |

* N(4) = 9 follows from N(3) = 6 and the slice inequality.
* Positive controls (`check_known.py`): all 81 translates of the product 9-point rule are found, and the unique
  15-point class contains the known rule.
* Cross-checks with the slice-size filter switched off give the same verdicts.
* The two largest intermediate lists (10-point rules, 28 MB / 16 MB) are not committed; `exact/SHA256SUMS_large.txt`
  gives their hashes and `run_all.sh` regenerates them.

**Consequences.**
* Slice inequality: N(7) ≥ 36, N(8) ≥ 54, N(9) ≥ 81, N(10) ≥ 122.
* χ₁₀ ≤ 15 and χ₁₂ ≤ 24 are optimal **among cubature-rule decompositions**. They are not shown optimal for χ.

## 4. Structure: the 4-block construction, the rate 3/8, and no L4 for m ≤ 20 in these families

**Reduction to a block.** Take a V4-invariant rule on Q4 × Z₃ᵐ. Its V4-orbits on Q4 are 9 swap pairs S(k,e) and 3
constants C(c). The moment conditions reduce exactly to two pieces of data:
* the constants carry the three slices of a rule Y on m+1 coordinates;
* the pairs carry three measures M_k on Z₃ᵐ × Z₃ with Σ_k comp₀(M_k) = 1/3, Σ_k comp₁(M_k) = 0 and
  comp₂(M_k) = −h_Y/3 (h_Y the slice function of Y).
The size is |Y| + 2 Σ_k |M_k|.

**Balanced family bound (proof).** If each 9·comp₀(M_k) is itself an m-rule, the size is ≥ N(m+1) + 6N(m). With
N(1..4) = 2, 3, 6, 9 this gives 15, 24, 45 and 69 at n = 5..8, and all four are attained.

**Derived extension (rate 3/8).** Taking Y derived from the measure M₀ (Y(x,c) = 3 Σ_e M₀(x,e)(1 − ω^{2(e−c)}))
makes every condition linear in M₀. With M₀ a labelled optimal m-rule and a translation symmetry this gives an
explicit rule of size 8N(m) on m+4 coordinates: 16, 24, 120, 192 for m = 1, 2, 5, 6. A factor 8 per 8 qubits is
exactly γ = 3/8. This is very likely the mechanism behind the 3/8 rate, but we have not seen Bevins' construction.

**The "Fibonacci" conjecture of session 1** (N(n) = N(n−1) + N(n−2)).
* The observed values are explained instead by 6N(n−4) + N(n−3) (15, 24, 45, 69) and by 8N(m) (24, 120, 192).
* The balanced family cannot give 39 at n = 7 (bound 45). The full family is still open there: N(7) ∈ [36, 45].

**No L4 for m ≤ 20 from these families.** The L4 caps are 38, 63, 107, 181 at m = 14, 16, 18, 20.

| m | balanced 4-block family: proved lower bound | derived construction gives | cap |
|---|---|---|---|
| 14 | N(4) + 6N(3) = 45 | 48 | 38 |
| 16 | N(5) + 6N(4) = 69 | 72 | 63 |
| 18 | N(6) + 6N(5) = 114 | 120 | 107 |
| 20 | N(7) + 144 ≥ 180 | 192 | 181 |

The derived construction is a special case of the balanced family, so the lower bounds cover it too.

The single open case is N(7) ≤ 38:
* a 7-coordinate rule with ≤ 38 points would itself be L4 at m = 14, and it cannot lie in the balanced 4-block family;
* N(7) ≤ 37 would also reopen m = 20 through the block construction.
* No symmetry class searched at n = 7 (both sessions) gave a rule with fewer than 45 points. Where the MILP finished, it
  proved no rule with ≤ 40 points in that class.
* N(7) ≤ 38 is neither excluded nor found.

*Scope.* These are statements about the balanced 4-block family, which contains the derived construction.
Unbalanced 4-block rules are covered only by the negative searches in §5. For the whole cubature family at m = 16–20, only the
slice-inequality bounds above (54, 81, 122) are proved, and they do not exclude L4 there. None of this bounds χ
itself: other stabilizer decompositions need not come from cubature rules.

## 5. What failed (session 2; details and every MILP bound in `log.md`)

* V4 family at n = 6 with a cap of 23 points: no result in 1800 s.
* Relaxed (unbalanced) block extensions: never better than the balanced values.
* GHZ-slice partner rules, pair-rule MILPs, reweighted-L1 heuristics: weak.
* Q4² × Z₃² classes at n = 10: 231–333 after 600 s.
* Q4³ at n = 12: best 873, class MILP bound 516 > 511 (and m = 24 is beyond the checker's 20 qubits).
* Joint optimisation over the derived family: never below 8N(m).
* Test of 114 at n = 9 (24-rule block, |M₀| ≤ 15): inconclusive (time limit without a bound).
* Box-inequality 0/1 ILP: too slow for HiGHS.

## 6. Sources and disclosure

**Sources opened (session 1; details in report_session1.md §6).**
* The task files of `rep-face-stabilizer-rank` in the OpenPhysics-Bench dataset
  (https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench), without `solution/` or `private/`.
* The arXiv abstract page of Labib & Russo, arXiv:2605.28586 (https://arxiv.org/abs/2605.28586).

**Session 2** opened no web sources. It used only local copies of the same task files and checker, and session 1's
own code and results.

**Bevins (arXiv:2610.17500).**
* Not opened, in either session. The same holds for the unitaryfoundation "stabrank" leaderboard, repository and
  package, and for any later source.
* Bevins' headline counts (χ₁₀ ≤ 15, χ₁₂ ≤ 24, χ₂₀ ≤ 192; γ ≤ 3/8 asymptotically) come from the public Physics
  Commons problem page (https://openrsi.foundation/openrsi-physics/#task-rep-face-stabilizer-rank). It was opened by
  the contributor and relayed to the agent:
  * in session 1, only after the 15- and 24-point rules had been found (commits a27142c and d864bf1);
  * in session 2, from the start.
* So the m = 14–20 entries were constructed knowing the target count 192, but not Bevins' method.

Qassim–Pashayan–Gosset (arXiv:2106.07740) and Sinha–Lovitz (arXiv:2610.06819) were not opened; they are mentioned
only as described in the task statement. All code was written in this work.
