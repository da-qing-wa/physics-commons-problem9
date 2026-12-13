# Problem 9 — stabilizer rank of many copies of the face state: report

**Result (independent reproduction, L3).** χ(F^{⊗10}) ≤ **15** and χ(F^{⊗12}) ≤ **24**. Both come with explicit
decompositions into stabilizer states, built from cubature rules on μ₃ⁿ (§1–2b). The best exponent is
γ = log₂(24)/12 = **0.382080**. The official checker (`tests/check.py`) accepts the submission:
**valid, milestone L3, score 28.3333** (see `check_output.txt`).

These counts **coincide with counts already reported by Bevins** (arXiv:2610.17500). According to the public
Physics Commons problem page, Bevins reports χ₁₀ ≤ 15, χ₁₂ ≤ 24 and χ₂₀ ≤ 192. This submission is an independent
reproduction of the first two, found without access to Bevins' construction (see §6). We did not reproduce
χ₂₀ ≤ 192, which has a better exponent (log₂(192)/20 = 0.3792) than ours. Relative to the literature the task cites
up to early October 2026 (Qassim–Pashayan–Gosset 2021; Labib–Russo 2026, exponent log₂(3)/4 = 0.396241), the
exponent is lower. We make no claim of a new record.

Beyond the decompositions, this report contributes two things:
* **A proved lower bound inside the cubature-rule class:** 2N(n) ≥ 3N(n−1) (§1).
* **A conjecture:** the observed minimal sizes N(2..6) = 3, 6, 9, 15, 24 may continue as N(n) = N(n−1) + N(n−2).
  This is unproven (§4), and so is optimality of 15 and 24 outside the symmetry classes searched.

| m | 1 | 2 | 4 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| r_m | 2 | 2 | 3 | 9 | **15** | **24** |
| log₂(r_m)/m | 1 | 0.5 | 0.39624 | 0.39624 | **0.39069** | **0.38208** |

Coefficients are omitted. For every m ≤ 12 and r ≤ 128 the checker solves for them exactly over Z[ζ].

L4 (γ < 3/8) was **not** reached. The searches for it are described in §4.

Note on the score: the checker's `score_for` maps log₂(3)/4 → 3/8 linearly onto 5 → 40 points, which gives 28.33 here.
The table in task.md would give about 18.9. We report the checker's value.

## 1. Reduction: face-basis GHZ pairs and "cubature rules" on μ₃ⁿ

Write |F⊥⟩ for the state orthogonal to |F⟩, and let C be the order-3 Clifford with C X C† = Y, C Y C† = Z,
C Z C† = X (C = HSHS up to phase). C fixes |F⟩ up to a phase, and C|F⊥⟩ has the phase of C|F⟩ times ω = e^{2πi/3}. So on the basis {|F⟩, |F⊥⟩}, C acts as diag(1, ω) up to a global phase.

* **Key two-qubit fact** (found by exhaustive search, `code/t_m4.py`, `code/t_blocks.py`):
  b = |00⟩ + i|11⟩ is, in the face basis, the GHZ state (|FF⟩ + i|F⊥F⊥⟩)/√2. Applying C to its first qubit gives
  |FF⟩ + iτ|F⊥F⊥⟩ with τ ∈ μ₃ = {1, ω, ω²}. All three are stabilizer states.
* For m = 2n qubits grouped in n pairs and a point τ ∈ μ₃ⁿ, the product state B(τ) = ⊗ₚ (|FF⟩ + iτₚ|F⊥F⊥⟩) is a
  stabilizer state, and
  Σ_τ c_τ B(τ) = Σ_{S⊆[n]} i^{|S|} (Σ_τ c_τ τ^S) |S⟩_F , τ^S = Π_{p∈S} τₚ.
  Hence **|F⟩^{⊗2n} = Σ_τ c_τ B(τ) as soon as Σ_τ c_τ τ^S = 0 for every nonempty S and Σ_τ c_τ ≠ 0.**
  Equivalently: Σ_τ c_τ Π_p (1 + z_p τ_p) ≡ 1 as a polynomial in z ∈ ℂⁿ (a cubature rule on μ₃ⁿ exact for all
  multilinear polynomials at the origin).
* Let N(n) be the least support of such a rule. Then **χ(F^{⊗2n}) ≤ N(n)**. Products of rules are rules, so N is
  sub-multiplicative.
* Known values recovered this way: N(1)=2, N(2)=3 (the diagonal rule {(t,t)} gives the 3-term identity at m=4),
  N(3)=6, N(4)=9 (both proven optimal by exhaustive search / MILP). Subgroup rules give 3^{n/2}, i.e. log₂(3)/4.
* **Lower bound for this family (proved):** substituting z₁ = −x̄ (x ∈ μ₃) kills the points with τ₁ = x and leaves a
  rule in n−1 variables, so 2N(n) ≥ 3N(n−1). Hence N(4) ≥ 9, N(5) ≥ 14, N(6) ≥ 21; asymptotically the family
  cannot go below exponent log₂(3/2)/2 ≈ 0.292.

## 2. The 15-point rule on μ₃⁵ (⇒ χ(F^{⊗10}) ≤ 15)

Points are written as exponent vectors x ∈ Z₃⁵ (τ = ω^x):

```
(0,0,0,0,2) (0,0,2,2,2) (0,1,0,1,0) (0,1,1,0,2) (0,2,0,2,1)
(1,0,0,1,2) (1,0,1,0,0) (1,1,1,1,0) (1,1,2,2,0) (1,2,2,1,1)
(2,0,2,0,1) (2,1,1,2,1) (2,2,0,0,2) (2,2,1,1,0) (2,2,2,2,1)
```

Structure (after the translation x₄ ↦ x₄+1, which preserves rules): the prefixes (x₀..x₃) are
* the three constant vectors c·𝟏, with x₄ = c (weight 1/9 each), and
* the 12 vectors that take value a on one pair and b on the other pair of a perfect matching M_k of {0,1,2,3},
  where M₀={01|23}, M₁={02|13}, M₂={03|12}, a ≠ b and k ∈ {a,b}; for these x₄ = a + b − k (weights of modulus
  1/(9√3)).
Every coordinate has slices (5,5,5). The rule has an automorphism group of order 24 (S₄ on the first four coordinates,
odd permutations combined with negation and a translation). It was found by a symmetry-reduced MILP (§3), and with the
symmetry group "V₄ + twisted 3-cycle" the MILP proves 15 is optimal inside that symmetry class.

The 15 stabilizer states on 10 qubits are the products B(τ) for these points (pair p = qubits 2p, 2p+1; state of a
pair: (C^{x_p} ⊗ I)(|00⟩ + i|11⟩) in affine normal form). The checker finds the coefficients itself and verifies the
identity exactly over Z[ζ].

## 2b. The 24-point rule on μ₃⁶ (⇒ χ(F^{⊗12}) ≤ 24, the best exponent)

```
(0,0,0,0,0,1) (0,0,0,0,1,2) (0,0,1,1,0,1) (0,0,2,2,1,2) (0,1,0,1,2,2) (0,1,1,0,1,0)
(0,2,0,2,0,0) (0,2,2,0,2,1) (1,0,0,1,1,0) (1,0,1,0,2,2) (1,1,0,0,0,1) (1,1,1,1,1,1)
(1,1,1,1,2,2) (1,1,2,2,2,0) (1,2,1,2,1,1) (1,2,2,1,0,2) (2,0,0,2,2,1) (2,0,2,0,0,0)
(2,1,1,2,0,2) (2,1,2,1,1,1) (2,2,0,0,1,2) (2,2,1,1,2,0) (2,2,2,2,0,2) (2,2,2,2,2,1)
```

* Weights (unique, by least squares on the 64 × 24 moment system): 18 points have weight 1/27, and 6 points have
  weight e^{∓iπ/6}/(9√3) (three with x₅ = 1, three with x₅ = 2).
* Slices: (8,8,8) on coordinates 0–4 and (6,9,9) on coordinate 5.
* Automorphism group of order 24: S₄ on coordinates 0–3, combined with translations and negation as for the
  15-point rule.
* **How it was found.** It came from the symmetry-reduced MILP with group ⟨(01)(23), (02)(13), (123)+translation
  by 2 on coordinates 0–4⟩, which has 81 orbits. The solve took 2 s and proved 24 optimal in that class. The same
  class with the translation on all 6 coordinates gives 27, and with the translation on coordinates 0–3 only it
  gives 45.
* **Independent derivation as an "extension" of the 15-point rule.** Lift each point of the 15-point rule to
  x₅ ∈ {1, 2} and add a free slice at x₅ = 0. The extension MILP (`code/extend.py`) searches all 2¹⁵ lift
  patterns and every slice, and proves that the best result is 15 + 9 = 24 (HiGHS, 574 s).

**Slice identity** (used for the lower bound and the extension method). Write a rule as
Σ_t (1 + z_n ω^t) g_t(z′) = 1, where g_t is the generating function of the slice x_n = t. Then
g_t = 1/3 + ω^t h for one function h. Consequently:
* any two slices, suitably reweighted, form an (n−1)-coordinate rule;
* the third slice is determined by the other two: g₂ = −ω g₀ − ω² g₁.

Conversely, take an (n−1)-rule R, split it into two parts that become slices 0 and 1, and add the forced
third slice. This gives an n-rule with |R| + rank(third slice) points. Every n-rule whose slices 0 and 1 have
disjoint projections arises this way. For a fixed R, the extension MILP searches all such constructions.

## 3. Searches (all code in `code/`, log in `log.md`)

| What | Script | Outcome |
|---|---|---|
| Exhaustive stabilizer enumeration m ≤ 5, C-orbit spans | `stabenum.py`, `t_m4.py`, `coset.py` | m=4: 27 single C-orbits span F⁴; m=3, m=5: none |
| Exhaustive cubature rules | `cub_exh.py` | N(3)=6 (186 rules through 0) |
| MILP for rules (HiGHS via scipy) | `cub_milp.py` | N(4)=9 proven; n=5,6 full MILP weak in 1 h (18, 32) |
| Symmetry-reduced MILP | `cub_sym.py` | **n=5: 15** (perm (01)(23)); 17 with one transposition; 18 for cyclic/translation symmetries; **n=6: 24** (§2b) |
| Extension MILP (lift an (n−1)-rule + free slice) | `extend.py`, `extend_sym.py` | 15 → 24 proven optimal over all lifts; 24 → n=7: 45 (§4) |
| Covering / two-coset constructions | `twocoset*.py`, `cover_ls.py`, `cover_exh.py` | (r,q)=(1,3) at n=6 proven impossible; none found at n=8 |
| General product alphabets (single qubits, symmetric pairs) | `sites.py` | no improvement (m=3: 3–4, m=6: 11 in 900 s) |
| BSS-style annealing over arbitrary stabilizer states, with C-orbit mode | `anneal.py` | finds m=4 rank 3 instantly; m=6 (3 states), m=7 (6), m=8 (6): not found |

(Searches for n ≥ 7 are described in §4.)

## 4. Larger m and the attempt at L4 (γ < 3/8) — not reached

L4 needs r < 2^{3m/8}, i.e. at most 7, 13, 22, 38, 63, 107, 181 states at m = 8, 10, …, 20. Inside the
cubature-rule family this means N(4) ≤ 7, N(5) ≤ 13, N(6) ≤ 22, N(7) ≤ 38 or N(8) ≤ 63, and so on.
* N(4) = 9 is proven.
* The lower bound 2N(n) ≥ 3N(n−1) gives N(5) ≥ 14 and N(6) ≥ 21.

The sequence N(2..6) = 3, 6, 9, 15, 24 satisfies N(n) = N(n−1) + N(n−2) from n = 4 on. If that continued it would
give N(7) = 39 (γ = 0.3775: better than now, but not L4), N(8) = 63 (γ = 0.3736 < 3/8, L4) and N(10) ≤ 165.
This is a **conjecture** only, not a theorem. We did not find the n = 7 or n = 8 rules it predicts.

What was tried for n = 7 (m = 14) and beyond:

| Search | Outcome |
|---|---|
| Symmetric MILP, the class of the 24-rule extended to 7 coordinates (A₄-type group, translation on coordinates 0–4) | best 45; dual bound 39 after 1500 s; **no rule with ≤ 40 points** (cap 40, proven infeasible in 1525 s) |
| Same group, translation on 0–5 / on all coordinates | 45 (bounds 36 / 27, 1500 s) |
| Subclasses with an extra transposition or 3-cycle of coordinates 4–6, size capped at 40 (3 classes) | all proven infeasible (1 s, 108 s, 1034 s) |
| Extension of the 24-rule to n = 7 (all 2²⁴ lifts + free slice, `extend.py`) | 56 after 3000 s (bound 4): too large to solve |
| Same, restricted to lifts invariant under the rule's A₄ / V₄ symmetry (`extend_sym.py`) | 24 + 21 = 45 (proven optimal for A₄-invariant lifts); V₄: 45 (bound 13) |
| Extensions of two different 9-point rules on μ₃⁴ to n = 5 | 16 and 17, so the 15-point rule is **not** such an extension; the "Fibonacci" structure is not simply iterated extension |
| Two-block symmetric MILPs (two A₄ blocks, optional extra coordinates) at n = 8, 9, 10 | 189 at n = 9, 174 at n = 9 (other twist), 567 at n = 10: far worse than products |
| Variants of the n = 6 class (13 translation vectors on coordinates 4–5, with or without swapping them) | 24 is never beaten: 27, 45 or 72 |
| Symmetric-pair alphabet split into C-orbits (`yorbits.py`), n = 3 (m = 6) | 6 = N(3) for each extra orbit (2 of 4 proven within 200 s): no gain from non-GHZ pair states |

Why it did not work: the MILP is fast only when the symmetry class is small (≤ 243 orbits). In every class of that
size we tried at n = 7, the optimum is ≥ 41. Classes large enough to contain a hypothetical 38- or 39-point rule,
including the full extension of the 24-rule, were beyond HiGHS in 25–50 minutes on 1–4 threads. Our lower bound
for the family is only N(7) ≥ 32, so we cannot rule out N(7) ≤ 38. A better structural guess (which symmetry a
39-point rule would have) is the most promising next step.

Products give nothing new: every product of the found rules has the exponent of its best factor (e.g. m = 22 from
15 × 24 = 360 > 2^{8.25}).

## 5. Reproduction

```
cd code
python3 cub_sym.py 5 500 p:1,0,3,2,4 p:2,3,0,1,4 "g:0,2,3,1,4|2,2,2,2,2"   # 15-point rule, < 1 s
python3 cub_sym.py 6 500 p:1,0,3,2,4,5 p:2,3,0,1,4,5 "g:0,2,3,1,4,5|2,2,2,2,2,0"   # 24-point rule, ~2 s
python3 extend.py ../results/rules.json 10 600       # 24 again, as the optimal extension of the 15-point rule
python3 analyze_rule.py "<rule>" out.json                                    # states + float check
python3 build_submission.py ../submission/decompositions.json ../results/rules.json
python3 -I /path/to/check.py /abs/path/to/submission
```
Requirements: Python 3.10, numpy, scipy (HiGHS MILP). Thread caps OMP_NUM_THREADS=1..4.

## 6. Sources and disclosure

**Sources opened in this work.**
* The task statement (`environment/task/task.md`), `README.md`, `tests/proposal.md` and the checker
  `tests/check.py` of the task `rep-face-stabilizer-rank` in the OpenPhysics-Bench dataset
  (https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench). They were fetched file by file; the
  package's `solution/` and `private/` folders were not fetched.
* The arXiv abstract page of Labib & Russo, arXiv:2605.28586 (https://arxiv.org/abs/2605.28586), abstract only.
  Their accompanying library was not opened. The 3-term m=4 identity used here was rediscovered independently by
  exhaustive search.

Qassim–Pashayan–Gosset (arXiv:2106.07740) and Sinha–Lovitz (arXiv:2610.06819) were not opened. They are cited only
as described in the task statement.

**Relation to Bevins (arXiv:2610.17500).**
* We did not open Bevins' paper, the unitaryfoundation "stabrank" leaderboard, its repository or its package. We
  have not seen any of Bevins' constructions.
* An earlier session, before this one, saw only headline counts from the Physics Commons problem summary: that
  Bevins reports finite certificates and an asymptotic bound of 3/8.
* The specific counts χ₁₀ ≤ 15, χ₁₂ ≤ 24 and χ₂₀ ≤ 192 reported on the public Physics Commons problem page were
  told to us by the contributor only after our rules had been found. Our χ₁₀ = 15 and χ₁₂ = 24 coincide with the
  first two.
* The rules were found by our own symmetry-reduced MILPs and committed when found:
  * the 15-point rule in commit `a27142c` (2026-12-12 23:31:17 −0500);
  * the 24-point rule in commit `d864bf1` (2026-12-12 23:35:44 −0500).
  The surrounding search history is in `log.md` and in the agent trajectory.
* We do not know whether our rules are the same as Bevins' constructions. Our γ = 0.38208 is above both the
  reported asymptotic bound 3/8 and the exponent of the reported χ₂₀ ≤ 192.

No source dated after 2026-11-01 was used, apart from the counts relayed after the fact as stated above. All code
was written in this work.
