# Problem 9 — stabilizer rank of many copies of the face state: report

**Result.** χ(F^{⊗10}) ≤ **15**, with an explicit decomposition into 15 stabilizer states. This gives
γ = log₂(15)/10 = **0.390689** < log₂(3)/4 = 0.396241, the best exponent in the pre-freeze literature cited by the
task (Qassim–Pashayan–Gosset 2021; Labib–Russo 2026). The official checker (`tests/check.py`) accepts the
submission: **valid, milestone L2, score 14.1478** (see `check_output.txt`).

The submission lists, for m = 1, 2, 4, 8, 10, 12, the ranks 2, 2, 3, 9, **15**, 27. Coefficients are omitted, so the
checker solves for them exactly (every m ≤ 12 and r ≤ 128).

## 1. Reduction: face-basis GHZ pairs and "cubature rules" on μ₃ⁿ

Write |F⊥⟩ for the state orthogonal to |F⟩, and let C be the order-3 Clifford with C X C† = Y, C Y C† = Z,
C Z C† = X (C = HSHS up to phase). C fixes |F⟩; on the pair basis {|F⟩, |F⊥⟩}, C|F⊥⟩/C|F⟩-phase = ω = e^{±2πi/3}.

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

## 2. The new 15-point rule on μ₃⁵ (⇒ χ(F^{⊗10}) ≤ 15)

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

## 3. Searches (all code in `code/`, log in `log.md`)

| What | Script | Outcome |
|---|---|---|
| Exhaustive stabilizer enumeration m ≤ 5, C-orbit spans | `stabenum.py`, `t_m4.py`, `coset.py` | m=4: 27 single C-orbits span F⁴; m=3, m=5: none |
| Exhaustive cubature rules | `cub_exh.py` | N(3)=6 (186 rules through 0) |
| MILP for rules (HiGHS via scipy) | `cub_milp.py` | N(4)=9 proven; n=5,6 full MILP weak in 1 h (18, 32) |
| Symmetry-reduced MILP | `cub_sym.py` | **n=5: 15** (perm (01)(23)); 17 with one transposition; 18 for cyclic/translation symmetries |
| Covering / two-coset constructions | `twocoset*.py`, `cover_ls.py`, `cover_exh.py` | (r,q)=(1,3) at n=6 proven impossible; none found at n=8 |
| General product alphabets (single qubits, symmetric pairs) | `sites.py` | no improvement (m=3: 3–4, m=6: 11 in 900 s) |
| BSS-style annealing over arbitrary stabilizer states, with C-orbit mode | `anneal.py` | finds m=4 rank 3 instantly; m=6 (3 states), m=7 (6), m=8 (6): not found |

(Further searches for larger n are described in §4.)

## 4. Larger m

PLACEHOLDER — to be completed.

## 5. Reproduction

```
cd code
python3 cub_sym.py 5 500 p:1,0,3,2,4 p:2,3,0,1,4 "g:0,2,3,1,4|2,2,2,2,2"   # 15-point rule, < 1 s
python3 analyze_rule.py "<rule>" out.json                                    # states + float check
python3 build_submission.py ../submission/decompositions.json ../results/rules.json
python3 -I /path/to/check.py /abs/path/to/submission
```
Requirements: Python 3.10, numpy, scipy (HiGHS MILP). Thread caps OMP_NUM_THREADS=1..4.

## 6. Sources and disclosure

Sources opened: the task statement (`task.md`) and checker from the OpenPhysics-Bench package; the arXiv abstract
page of Labib & Russo, arXiv:2605.28586 (https://arxiv.org/abs/2605.28586) — only the abstract; the 3-term m=4
identity used here was rediscovered independently by exhaustive search, and their accompanying library was not opened.
Qassim–Pashayan–Gosset (arXiv:2106.07740) and Sinha–Lovitz (arXiv:2610.06819) were not opened; they are cited only
as described in the task statement.

Disclosure: an earlier session (before this one) saw only headline counts from the Physics Commons problem summary
(that Bevins, arXiv:2610.17500, reports finite certificates and an asymptotic bound of 3/8), never any construction.
Bevins' paper, the unitaryfoundation "stabrank" leaderboard/repository/package, and the package's `solution/` and
`private/` folders were not opened. No source dated after 2026-11-01 was used. All code was written in this session.
Our γ = 0.3907 is above 3/8, so we make no claim relative to the asymptotic bound reported by Bevins; we cannot compare
with Bevins' finite certificates because we have not seen them.
