# Log — Physics Commons Problem 9 (rep-face-stabilizer-rank)

## 2026-12-12
- Re-checked issues: `gh issue list ... --search '"Problem 9"'` → only #9, an unrelated "[New problem]" issue. No solution issues.
- Fetched task.md, check.py, README.md, proposal.md with hf_hub_download (no solution/ or private/).
- Copied tests/check.py to checker/ (run from there with `python3 -I check.py /abs/submission`).
- Infrastructure: code/stab.py (face state, ANF <-> vector, lstsq verifier, C = HSHS order-3 Clifford X->Y->Z),
  code/stabenum.py (exhaustive ANF enumeration; counts 6, 60, 1080, 36720 for m=1..4 — correct).
- C-orbit search (t_m4.py): m=3 no single C-orbit spans F^3 (min residual 0.137). m=4: 27 states s with
  F^4 in span{s, Cs, C^2 s}; e.g. s = (|00>+i|11>)^{(x)2} (shift 0000, basis 1100,0011, d=[1,1]).
- Reformulation ("C-coset"): with P = (1/3)sum_j lambda^-j C^{(x)m j}, F^m = P v iff the F-basis components of v
  vanish on all F-strings of F⊥-weight ≡ 0 mod 3 except the all-F string. So chi(F^m) <= 3 r'(m),
  r'(m) = min stabilizer rank of such v. m=4: r'=1.
- F-basis analysis (t_blocks.py): b=(|00>+i|11>) = (|FF> + i|F⊥F⊥>)/sqrt2, an F-basis GHZ. C on one qubit maps it to
  |FF> + i w^k |F⊥F⊥>. => for m=2n: sum_tau c_tau (x)_p b(tau_p) = F^{2n} iff the complex weights c on tau in mu_3^n have
  all multilinear moments sum c_tau tau^S = 0 for S != {} (and sum c != 0). So chi(F^{2n}) <= N(n) := min support of
  such a "cubature rule" on mu_3^n. Subgroup rules give 3^{n/2} (= known log2(3)/4). Non-subgroup rules might be better.
- cubature.py / cub_exh.py: exhaustive N(2)=3, N(3)=6 (186 rules through the origin at n=3, none of size <=5).
- Lower bound (proof): the identity sum_tau c_tau prod_p (1+z_p tau_p) == 1 holds for all z in C^n; setting z_1=-conj(x)
  leaves a rule on n-1 coords supported on {tau: tau_1 != x}. Summing over x: 2N(n) >= 3N(n-1). Hence N(4) >= 9
  (so pair-GHZ rules cannot beat 9 at m=8; killed the n=4,k=7 exhaustive run). N(5)>=14, N(6)>=21, N(8)>=48, N(10)>=108.
  L4 targets: N(6)<=22, N(8)<=63, N(10)<=181 — not excluded.
- cub_milp.py (scipy HiGHS MILP, |Re c|,|Im c| <= 4 y): proves N(3)=6 (0.3 s), N(4)=9 (52 s); 9-rule found is
  not a subgroup translate pattern in the obvious way but has size 9 = 3^2.
- rules.py: rule T -> states (x)_p (C^{k_p} (x) I)(|00>+i|11>) in ANF.  t_sub_small.py builds m=1 (2 states) and m=4 (3
  states, diagonal rule). Official checker: valid, milestone L1, score 5.0, best exponent 0.396240625.
- Launched MILP n=5 and n=6 (1 h limit each), logs runs/milp_n5.log, runs/milp_n6.log.
- sites.py (general product-alphabet MILP): single-qubit product alphabets are weak (m=2:3, m=3:4 not proven);
  pair-GHZ + single (PS) m=3: 3. t_logical.py: the only 4-qubit stabilizer states inside span{FF,F⊥F⊥}^{(x)2} are the
  9 products of pair-GHZ states (no entangled "logical" alphabet).
- compose.py: exact tensor products of decompositions, coefficients in Q(zeta) (block coefficients from the checker's
  exact solver, re-verified with its verify_exact). Test: m=8 = (m=4)^2, 9 states, exact check passes.
- cub_sym.py (symmetry-reduced MILP; perms/translations): n=5 with Z5 cyclic, diagonal translation, or both: optimum 18
  (in-class). n=5 with a single transposition (p:1,0,2,3,4): found a 17-point rule (600 s limit, not proven optimal)
  -> non-product rules beating N(1)N(4)=N(2)N(3)=18 exist. (17 at m=10 is still > 3^{2.5}=15.6.)
- Two-coset construction idea: T = K u (u+K), K = rowspace(H) (r x n over GF(3)), works iff no nonzero 0/1 s has
  (Hs, y.s) in {(0,0),(0,2)}; cost 2*3^r. n=4,r=1 and n=6,r=2 impossible by the lower bound (random search: 0 hits).
  n=8,r=3 (cost 54 => chi(F^16)<=54, L4) — 2M random samples: 0 hits; annealing running (runs/twocoset_n8.log).
- Covering construction generalising two-coset: uniform on K=rowspace(H) (r rows) convolved with q two-point measures
  {0,u_j} (each kills moments with u_j.s == 1): rule of size <= 3^r 2^q iff every nonzero s in {0,1}^n has H s != 0 or
  some u_j.s == 1. cover_ls.py (annealing) reproduces small cases. cover_exh.py (exhaustive, r<=1): n=6, (r,q)=(1,3)
  (cost 24, would be L3) is IMPOSSIBLE (all 16 row types). Two-coset n=8 r=3 annealer stuck at 1 violation (stopped).
- Full MILP n=5, n=6 still running at this point; queue1 (n=6 perm-symmetric MILPs, PPSSS m=7, PPPPPS m=11) queued.
- anneal.py (BSS-style, random Clifford-gate moves, optional C-orbit mode): m=4 plain r=3 fails in 20k steps x5;
  C-orbit mode (1 free state -> 3 states) finds a rank-3 decomposition at once. Running C-orbit mode m=6 (3 states),
  m=7 (6), m=8 (6): runs/anneal_corbit.log.

### 23:31 — L2 reached
- Full MILPs (1 h each): n=5 -> 18, n=6 -> 32 (dual bounds 11; weak). YYY (symmetric-pair sites, m=6): 11 in 900 s (weak).
  C-orbit annealing: m=6 (1 orbit) best residual^2 0.278, m=7 (2 orbits) 0.18, m=8 (2 orbits) 0.30 — no hits.
- Symmetry-reduced MILP n=5 with permutation (0 1)(2 3) (`cub_sym.py 5 600 p:1,0,3,2,4`, 135 orbit variables):
  **15-point rule** (time limit hit, bound 11). Points (Z_3^5, exponents of omega):
  (0,0,0,0,2),(0,0,2,2,2),(0,1,0,1,0),(0,1,1,0,2),(0,2,0,2,1),(1,0,0,1,2),(1,0,1,0,0),(1,1,1,1,0),(1,1,2,2,0),
  (1,2,2,1,1),(2,0,2,0,1),(2,1,1,2,1),(2,2,0,0,2),(2,2,1,1,0),(2,2,2,2,1).
  |weights| = 1/9 on the diagonal triple (t,t,t,t,t+2), 1/(9 sqrt3) on the other 12; all slices (5,5,5); no translation
  symmetry. => 15 stabilizer states on m=10 qubits (products of pair-GHZ states).
- Official checker on m=10 alone: valid, L2, score 14.1478, chi(F^10) <= 15, gamma = log2(15)/10 = 0.390689 < log2(3)/4.
- submission/ rebuilt (m=1,2,4,8,10,12) and checked: see check_output.txt.
- Automorphisms of the 15-rule (automorph.py): order 24, S4 on coords 0-3 (odd perms with negation+translation),
  coord 4 fixed. With generators V4 + twisted 3-cycle "g:0,2,3,1,4|2,2,2,2,2", cub_sym.py has 27 orbits and proves 15
  optimal within that symmetry class in <1 s.
- Explicit description (normalised): prefixes R in Z_3^4 = {c*1} u {a a b b along perfect matching M_k with k in {a,b}},
  matchings M_0={01|23}, M_1={02|13}, M_2={03|12}; last coord x4 = c on constants, a+b-k on patterns.
  Weights 1/9 (constants) and modulus 1/(9 sqrt3) (patterns).
- queue2: block-structured groups (twisted A4 per 4-block) for n=6,7,8,9 (runs/queue2.log).

### 23:35 — L3 reached
- Sequential runner runseq.sh (xargs mangled the quoted composite generators). queue2 results so far (n=6, block 0-3 with
  V4 + twisted 3-cycle, coords 4,5 extra): twist translation on all 6 coords -> 27; on coords 0-4 -> **24** (proven
  optimal in class, 2 s); on coords 0-3 only -> 45.
- **24-point rule on mu_3^6** (runs/rule24.txt, results/rules.json["12"]): weights 1/(9 sqrt3) on 6 points, 1/27 on 18;
  slices (8,8,8) on coords 0-4 and (6,9,9) on coord 5. Official checker on m=12 alone: valid, L3, score 28.3333,
  chi(F^12) <= 24, gamma = log2(24)/12 = 0.382080.
- submission rebuilt with m=12 -> 24; see check_output.txt.

## 2026-12-13

### 00:10 — towards L4
- Observation: N(2..6) = 3, 6, 9, 15, 24 satisfies N(n) = N(n-1) + N(n-2) from n=4 (Fibonacci-like). If it continued:
  39, 63, 102, 165 (63 at m=16 and 165 at m=20 would be L4). Not proven; searching.
- 24-rule dissection (dissect.py): slices (6,9,9) on coord 5; deleting either 9-slice leaves a valid 15-point 5-coord rule.
- exact_coeffs.py: checker's exact solver works directly at m=16 (81 states, 6 s) -> exact coefficients for m>12.
- extend.py / extend_sym.py: "extension MILP": lift a known (n-1)-rule R by a binary choice of last coordinate in {1,2},
  plus a free slice at 0. Algebra: the slice must equal 1 - (i/sqrt3) sum_r eps_r w_r f_r (eps = +-1), so
  N(n) <= |R| + min_eps rank(1 - (i/sqrt3) sum eps_r w_r f_r).
  * 15-rule -> n=6: 15 + 9 = 24 (full MILP 574 s, proven; with A4 symmetry 0 s).
  * 9-rules -> n=5: 16 or 17 (so the 15-rule is NOT an extension of a 9-rule).
  * 24-rule -> n=7 with A4 symmetry: 45 (slice 21, proven in class); full extension running.
- cub_sym n=7, twisted A4 with twist on coords 0-4 (analogue of the 24-rule class): incumbent 45, dual bound 39 (1500 s)
  => L4 at m=14 (<=38) impossible in this class. Twist on all coords: 45 (bound 27).
- Bug: runseq.sh wraps jobs in `timeout 1700`; the first n=8 runs (tl 3000) were killed silently. Relaunched with tl 1500.
- q4a/q4b: two-block (4+4, 4+4+1, 4+4+2) twisted-A4 classes for n=8,9,10.

### 00:20–01:05 — L4 attempts at n=7, wrap-up
- Full extension 24-rule -> n=7 (extend.py, 3000 s): incumbent 56, bound 4. Too large.
- extend_sym with V4 only: 45 (bound 13, 1500 s). A4: 45 proven.
- cub_sym n=7, translation (2,2,2,2,2,0,0): with KMAX=40 proven infeasible (1525 s) -> class optimum in 41..45.
  Subclasses with (56) / (456) / (45): <=40 infeasible.
- n=6 class scan (13 translation variants on coords 4,5, with/without swap): values 27, 45, 72 only.
- Two-block n=8/9/10 classes: 174..567, useless.
- yorbits.py (GHZ pair orbit + one other symmetric-pair C-orbit), n=3: 6, no gain.
- Checker score_for differs from task.md table (checker 28.33 vs table ~18.9 at gamma=0.38208). Reporting the checker value.
- Decision: stop. L4 not reached. Best: gamma = log2(24)/12 = 0.382080 (L3).

### 01:25 — framing after contributor's note
- Contributor relayed (after the rules were found) that the public Physics Commons problem page states Bevins
  (arXiv:2610.17500) reports chi10 <= 15, chi12 <= 24, chi20 <= 192. Our 15 and 24 coincide -> report and README
  reframed as an independent reproduction (commits a27142c, d864bf1), L3; no record claim. Pattern 3,6,9,15,24 kept
  as a conjecture only. Leftover search jobs stopped.


---

# Session 2 (2026-12-13): L4 push, new entries m=14..20, exact proofs N(5)=15, N(6)=24

## 2026-12-13

### [entry 1] — structure of the 15- and 24-rules (code/ana*.py)
- Normalised weights b = 3^{n/2} c take only the values 1·(12th root of unity) and sqrt3·zeta^{+-1}.
- Equivalent "local" form of the moment conditions: for all a in Z_3^n,
  sum_{sigma in {+-1}^n} b_{a+sigma} zeta^{-sum sigma} = 1   (zeta = e^{i pi/6}); i.e. b correlated with the product
  kernel psi = (0, zeta^-1, zeta)^{(x)n} is identically 1. Counting hits gives the known 1.5^n bound.
- 4-block structure: in both rules the prefix on coords 0-3 lies in Q4 = union of the three "matching planes"
  {x_i=x_j, x_k=x_l} of K4 (21 points). 15-rule: 3 constants + 12; 24-rule: all 21 prefixes (constants twice).
  In plane k the 15-rule uses the "cross" through (k,k) in the virtual coordinates (a,b), with x4 = the other one.
- A pair (a,a) spans the symmetric (Dicke) space {|00>, |01>+|10>, |11>} where the 3 alphabet points form the
  Fourier basis: a "virtual qutrit" site.

### [entry 2] — 4-block reduction (code/atoms.py)
- Q4 = points of Z_3^4 with nontrivial V4-stabiliser (V4 = {id,(01)(23),(02)(13),(03)(12)}); its V4-orbits ("atoms")
  are 9 swap-pairs S(k,e) = {(a,a,b,b),(b,b,a,a)} in plane M_k with {a,b} = Z3\{e}, and 3 constants C(c).
  Their moment vectors span exactly the 7-dim space of V4-invariant multilinear polys (rank 7, kernel 5).
- Explicit form of the known rules (raw coordinates, weights b = 3^{n/2} c):
  15-rule: pairs (k,k) -> x4=k, weight zeta; pairs (k,k+1) -> x4=k-1, weight zeta^-1; constants c -> x4=c-1, weight sqrt3.
  24-rule: all 9 pairs (k,e) -> (x4,x5) = (-(k+e+1), k-e), weight 1; constants c -> (c,1) weight sqrt3 zeta^-1 and
  (c+1,2) weight sqrt3 zeta.
- Reduced problem: a rule on (4-block) x E with atom measures Phi_{ke}, Psi_c on E is valid iff, with
  F_k^j = sum_e omega^{je} Phi_{ke}, G^j = sum_c omega^{jc} Psi_c:  sum_k F_k^0 = G^0 = 1/3, sum_k F_k^1 = G^1 = 0,
  F_0^2 = F_1^2 = F_2^2 = phi, G^2 = -3 phi.  Hence Psi_c = 1/9 - omega^c phi (the 3 slices of a rule on E+1 coords)
  and Phi_{ke} = (F_k^0 + omega^{-e} F_k^1 + omega^e phi)/3. Cost = sum_c R(Psi_c) + 2 sum_{k,e} R(Phi_{ke}) >= 3 N(|E|+1).
- MILPs: restricted to Q x Z3 with V4 symmetry: 15 proven optimal (3.7 s). Without symmetry, Q x Z3^2 (189 pts)
  only reaches 31 in 300 s -> unsymmetric runs on Q x Z3^3 / Q x Q stopped (useless).

### [entry 3] — GHZ costs and the block-extension construction
- GHZ-type targets 1 + gamma z1...zn (full MILP, proven): G+(n) (gamma in mu3) = 1,3,3,8,9 for n=1..5;
  G-(n) (gamma in -mu3) = 2,2,5,6 for n=1..4 (ghz.py).
- In the 15/24 rules: a_k = 1 for all k and psi = 9 phi is the top monomial of E (up to a phase):
  15: psi = zeta^2 z (in -mu3), 24: psi = omega^2 z1 z2 (in mu3). This gives the formula
  N(m+4) <= 3 G^{-eps}(m) + 6 G^{eps}(m+1)  (m>=1), reproducing 15 = 3+12 and 24 = 6+18, but only 45 at m=3.
- General block extension (blockext.py / blockext2.py): take any rule Y on m+1 coords, slice coordinate w with slice
  function h (g_c = 1/3 + omega^c h).  Constant atoms carry Y's slices (Psi_c = g_c/3, phi = -h/3).  Pair atoms
  carry M_k = T^k M0, where T = (affine symmetry sigma of E, e -> e+delta) with phi o sigma = omega^delta phi, and M0
  is a measure on E x Z3 with comp0 = 1/9, comp2 = phi, (I+L+L^2) comp1 = 0.  Result: a rule on m+4 coords with
  |Y| + 6|M0| points.  Lower bound inside the construction: |M0| >= |Y|/2 (kill one e-slice of M0 -> a slice of Y).
  Hence via this route: n=7 >= 39 (needs |Y|=9,|M0|=5), n=8 >= 63 (needs the 15-rule and |M0| = 8: exactly the L4 cap),
  n=9 >= 96 with Y = 24-rule (L4 needs |M0| <= 13), n=10 with Y a 7-coord rule.
- Validation: Y = diagonal (n=2) -> 15 (= 3 + 6*2), valid. Y = product 6-rule -> 30, Y = diag x diag -> 45.

### [entry 4] — what the block construction can and cannot do
- In the block construction the pair measure M0 projects (summing over e) onto a rule on E, so |M0| >= N(m); and the
  constants form a rule Y on m+1 coords, so cost = |Y| + 6|M0| >= N(m+1) + 6 N(m).  The minimum |M0| = N(m) is
  always attained by a *labelled* m-rule R (each point of R put at one e-slice), and then Y can be taken as the
  derived measure (|Y| <= 2|R|): N(m+4) <= 8 N(m) whenever the hidden-component condition can be met.
  => 24 = 8*N(2), and 8*24 = 192 = Bevins' reported chi_20; rate 8^{1/4} = 2^{3/4}, i.e. exactly gamma = 3/8.
  This is (very likely) the mechanism behind the 3/8 bound.  [We have not seen Bevins' construction.]
- With the cheapest compatible Y the recursion would read N(m+4) <= 6 N(m) + N(m+1): it reproduces 15 = 6*2+3,
  24 = 6*3+6, 45 = 6*6+9 (all values we have); predicts 69 (n=8), 114 (n=9), 189 (n=10, < 192) if compatible;
  asymptotically rho^4 = 6 + rho, rho = 1.6637, gamma -> 0.3672 < 3/8, but every value for n <= 10 stays above 2^{3n/4}.
- Consequence: no single-4-block construction reaches L4 for m <= 20: n=7 >= 45, n=8 >= 69 > 63, n=9 >= 114 > 107,
  n=10 >= 144 + N(7) which needs N(7) <= 37 (itself L4). The "Fibonacci" 39 at n=7 is not produced by this mechanism;
  15 = 8*2-1 and 24 = 8*3 are its real explanation.
- Other runs: G+(5) = 9 (proven). V4xV4-symmetric MILP on Q x Q (n=8, 144 orbits): 71 after 600 s (bound 38).
  Block extension 24-rule -> n=9 with the translation grading: MILP found |M0|=31 in 300 s (weak; lower bound 15).

### [entry 5] — relaxed block extension (blockext3.py, allsym.py)
- The pair measures need not each have comp0 = 1/9: only sum_k comp0(M_k) = 1/3 and sum_k comp1(M_k) = 0, with
  comp2(M_k) = phi for every k.  blockext3 imposes this with M_k = T^k M0.  Lower bounds for the V4-block family:
  cost >= |Y| + 2 max(N(m), sum_k |M_k|), |M_k| >= R(phi) = R(h_Y); i.e. cost >= |Y| + 6 R(h_Y).
- R(h) for the 15-rule sliced along coordinate 4: exactly 8 (MILP proven) -> V4-family n=8 cost >= 15+48 = 63 = L4 cap.
  So L4 at n=8 in this family needs every M_k to be an optimal 8-point realisation of phi (tight).
- GHZ-slice rules Y (slices 1 +- omega^c Z): relaxed extension gives 15 (m=1), 33 / 24 (m=2): no gain.
- Pair-rule bound model (pairmilp.py: two rules with opposite slice functions, |Y| + 2|X|): m=1 -> 12, m=2 -> 21 (bound 16);
  too weak to be useful (the splitting condition is what costs).

### [entry 6] 04:15 — new results (clock times from here on are real; entries 1-5 had wrong clock labels, now removed)
- R(h) (MILP-proven): 15-rule along x4: 8; diag-diag 9-rule along x0: 6; GHZ-slice m2s1 along x2: 3.
- Partner cost C(-h) = sum_e R(1 - 3 omega^e h) for 15-rule/x4: 11+10+10 = 31 (upper bounds; MILP bound 8 each, 250 s).
- Relaxed n=7 from diag-diag (53 symmetries): best 45 (no gain). 17-point Y with single-point slice function: 83 at n=7 (bad).
- Relaxed n=8 from the 15-rule: 99 best (killed).
- V4 family n=6 with cap 23 (runv4 Q,Z,Z, 1800 s): no solution found, no bound -> inconclusive.
- **Z2^3 8-block MILP, n=8 (gblock.py 3 2 0, 1800 s): 69-point rule, all slices (23,23,23), normalised weights {1, sqrt3};
  MILP bound 33.  N(8) <= 69 (m=16, gamma = log2(69)/16 = 0.3818).  Not L4 (cap 63).**  runs/gblock_k3_s2_z0_69.json
- Observation: 15, 24, 45, 69 all equal 6 N(n-4) + N(n-3): the block construction with Y an optimal (n-3)-rule and
  M0 a labelled optimal (n-4)-rule.  If this continued: N(9) <= 114, N(10) <= 189 (< 192 Bevins at m=20; still > cap 181).
- Testing: blockext4.py restricts M0 to points over slice projections of Y. 24-rule/x5 -> |M0|=20 -> 144 (not 114).
  Sweeps over all (w, killed slice) for 24-rule (n=9) and 45-rules (n=10) running; full-candidate run for n=9 too.

### [entry 7] ~04:35 — the 69-rule is Q4 x Q4; twisted block classes
- The 69-point n=8 rule from gblock lives in Q4 x Q4 (blocks {0,3,5,6}, {1,2,4,7}). Weight-preserving affine
  automorphism group (autgrp.py): order 32 = (V4 x V4) x| swap, pure permutations.
- qq.py (cand Q4 x Q4, V4 x V4, optional swap, simultaneous twisted 3-cycle (0,2,3,1) on both blocks + translation t):
  t = 2^8 or 1^8: **69 proven optimal in class** (26 orbits with swap: 0.1 s; 48 orbits without: 30 s).
  Other twists worse: A-only 117/189, half-translations 99/153, 22221111: 117/189, untwisted 3-cycle: 117.
  Plain V4xV4+swap: 69 (bound 40 at 100 s).
- n=9 restricted extension (blockext4) from the 24-rule along x0: 120 = 24 + 6*16 (not 114).
- Pattern: 15 = Q4 x Z (twist), 24 = Q4 x Z^2 (twist on coords 0-4), 69 = Q4^2 (twist on all).
  Next: Q4^2 x Z^k (n=9, 10) and Q4^3 (n=12: L4 needs <= 511 < 2^9, also the 512-state limit).

### [entry 8] 04:58 — twisted block classes, n = 7, 9, 10 (qq.py, q3.py, q4z.sh)
- Checker limit found: M_MAX = 20 qubits (check.py line 44) -> only m <= 20 (n <= 10) can be checked officially;
  a Q4^3 rule (m=24) could at most be an unchecked mathematical statement.
- Twisted Q4 x Z^k classes (V4 + 3-cycle (0,2,3,1) with translation t): n=4 (t=2222): 15; n=5 (t=2^5): 15;
  n=6 (t=2^5 0): 24, (t=2^6): 27; n=7 (t=2^5 00, 2^6 0): **45 proven optimal in class**; t=2^7: 45 (bound 33, 300 s).
- n=9, Q4^2 x Z, swap, twist t=2^8 0: **120 proven optimal in class** (125 s); t=2^9: 138 (bound 111 > 107 -> no L4 in that class).
- n=10, Q4^2 x Z^2, swap, t=2^8 00: 231 (bound 96, 600 s).
- n=9 restricted block extension sweep (all w, killed slice): best 120 (matches the class optimum above).
- n=10 block extension from 45-rules: 285 (diag-diag based), 225 (previous-session 45-rule): useless.

### [entry 9] 05:19 — Q4^3 (n=12) and more n=7/9/10 classes
- Q4^3, V4^3 x| S3 + simultaneous twisted 3-cycle, t = 2^12 (124 orbits, 3600 s): best 873, **MILP bound 516 > 511**:
  no rule of size <= 511 in this class (within the MILP's coefficient box |Re c|,|Im c| <= 4 in units of 3^{-n/2}).
- n=7 Q4 x Z^3 twisted: 45 proven optimal in class for t = 2^5 00, 2^6 0, 2^5 02, 2^5 10; t=2^4 000: 72 (bound 54).
- n=9 Q4^2 x Z without swap, t=2^8 0: 132 (bound 93).  n=10 Q4^2 x Z^2, t=2^8 00: 231 (swap, bound 96), 324 (no swap).
- Started exact-coefficient computation for m=14 (45), 16 (69), 18 (120) -> verify/ (official checker afterwards).

### [entry 10] ~05:25 — official checker on m=14, 16, 18
- exact_coeffs.py: exact verification True for m=14 (45 states, 1 s), m=16 (69, 10 s), m=18 (120, 113 s).
- Official checker (copy in verify/checker_run, `python3 -I check.py /abs/verify/submission_test`), submission =
  L3 entries (m=1,2,4,8,10,12) + new m=14,16,18 with exact coefficients:
  valid, level A, milestone **L3**, best exponent log2(69)/16 = 0.381782779 (was log2(24)/12 = 0.382083 at L3).
  Output: verify/check_output_test.txt.  Not L4.
- Block extension to n=10 from twisted-class 45-rule c45002 along x0: 225.

### [entry 11] 05:31 — derived 4-block extension: explicit 8 N(m) (ext8.py)
- Construction (all conditions linear in M0 alone): M0 a measure on E x Z3 with comp0(M0) = 1/9 (an m-rule / 9),
  Y *derived* from M0: Y(x,c) = 3 sum_e M0(x,e) (1 - omega^{2(e-c)})  (this realises G^0 = 3 comp0, G^1 = 0,
  G^2 = -3 comp2), so |Y| <= 2 |M0| when M0 has one label per point.  Conditions for M_k = T^k M0 (T = (sigma, e+delta)):
  L0 comp2 = omega^delta comp2 and (I + L1 + L1^2) comp1 = 0.  Result: rule on m+4 coords with |Y| + 6|M0| points.
- M0 restricted to R x Z3 for an optimal m-rule R, sigma = translation:
  m=1: 16, m=2: 24, m=5 (15-rule): 120 (t = e_5, delta=1), **m=6 (24-rule): 192 (t = 2 e_6, delta = 2), valid (err 6e-15)**.
  So N(m+4) <= 8 N(m) explicitly whenever such (t, delta) exists; 192 = Bevins' reported chi_20 (his construction not seen).
- Q4^2 x Z^2 class MILPs (n=10) stopped: 231..333 after 600 s each, not converging.
- Next: joint MILP over the whole derived family (M0 on Z3^m x Z3, min 6|M0| + |Y|) to see whether < 8 N(m) is possible
  (needs |Y| < 2|M0|); exact coefficients + checker for the m=20 entry.

### [entry 12] 05:55 — m=20 verified
- exact_coeffs m=20 (192 states): exact verify True (985 s, ~9.4 GB RAM).
- Official checker on L3 entries + m=14,16,18,20: valid, level A, milestone L3, score 33.0,
  best exponent log2(192)/20 = 0.379248125 (verify/check_output_test2.txt).  Not L4 (cap at m=20 is 181).
- Joint derived-family MILP (ext8j.py, min 6|M0|+|Y| over all of Z3^m x Z3): m=1: 16 (proven, pi=id), m=2: 24,
  m=3: 48 so far (bounds 15-22 after 60 s) -> no sign of beating 8 N(m) in the derived family.
- report.md drafted.

### [entry 13] 06:15 — last runs
- ext8j m=3: best 48 (60 s per type, bounds 13-22); m=6 (t=2e_1, delta=2, 1800 s): 287, bound 7 (hopeless size).
- q4z n=8 Q4 x Z3^4 twisted: 96, 90, 111, 93 (600 s each, bounds ~42).  Local git commit f397e32.
- Launched: balanced block with Y = 24-rule along x0, full candidates Z3^5 x Z3, cap |M0| <= 15 (=> 114 at n=9),
  one MILP per symmetry of h (17), 240 s each, 2 processes (n9q.sh -> runs/n9q_{a,b}.log).
- n9q: 4 of 17 symmetries tried (240 s each): time limit, no solution and no bound -> inconclusive; stopped at 06:27
  (no information per run). All of my jobs killed and confirmed gone (0 remaining).

## Session part 2 (2026-12-13, from 06:28): settle N(5), N(6) in the full cubature family (exact/)

### [entry 14] 06:28–06:45 — rigorous exhaustive machinery (exact/)
- Test: e (target moment vector) in span of A_S?  Rigorous rejection: rank of [A_S | e] over F_p (p = 2^31-1,
  omega -> 7^((p-1)/3)) equals |S|+1  =>  full rank over Q(omega)  =>  no rule on S (rankp.c/rankp.py, batched C).
  Survivors are decided by exact Gaussian elimination over Q(omega) with Fractions (qw.py).  No MILP, no
  coefficient box: all statements below are exact (computer-assisted).
- n=3 (stage3.py): sizes 1..5: 0 rules (sets / survivors: 27/0, 351/0, 2925/27, 17550/729, 80730/9396) => N(3)=6.
  Size 6: 296010 sets, 76797 survivors, exactly 837 6-rules (= 186*27/6, matches the L3 session).
- n=4 (stage4.py): slice inequality => a 9-rule has slices (3,3,3), each pair a disjoint 6-rule. Generated 2808
  candidates from the 837 6-rules: exactly **675 9-rules** (all 81 translates of the known one included).
- n=5 size 14 (stage5.py): slices (5,5,4) in every coordinate; C(4)+A(5), C+B(5) disjoint 9-rules, |A^B|<=1.
  60750 4-subsets C, 9720 ordered (A,B) pairs, all fail the slice-size filter; without the filter all 9720 are
  rejected rigorously mod p.  **=> N(5) = 15 (proven).**  Hence 2N(6) >= 45 => **N(6) >= 23**.
- Next: all 7-point full-support rules (n=3) -> all 10-point full-support rules (n=4) -> all 15-rules (n=5) ->
  test size 23 at n=6 (stage3b, stage4b, stage5b, stage6).

### [entry 15] 07:20 — n=3 7-point full rules; box-inequality ILP
- stage3b: n=3 7-point sets carrying a rule with all weights nonzero (exact RREF over Q(omega), full_rule in qw.py):
  17496 (of 888030; 456705 not rejected mod p), 1041 s.
- stage4b (10-point full rules at n=4): 2213973 candidates from 737991 slice triples, 209223 not rejected mod p;
  exact check ~10 ms each (~36 min). A sample of 300 survivors were all genuine full 10-rules -> the list will be large.
- Box inequality (rigorous, generalises the slice inequality): for any k coordinates and one excluded value in each,
  #(S n box) >= N(n-k).  0/1 ILP (boxilp.py, no complex coefficients): n=4 |S|=8 infeasible (0 s); n=5 |S|=14:
  time limit 120 s with and without projection (OR) variables -> too weak/slow for HiGHS; not pursued.

### [entry 16] 07:45 — 10-point full rules; symmetry reduction
- stage4b done: **204363** 10-point sets at n=4 carry a rule with all weights nonzero (exact; 2376 s). All have
  rank 10 mod p (independent) and contain no 9-rule: genuine 10-point rules.
- Orbits under G4 = translations x S4 (no negation; maps of coords 1-4 that fix the slice coordinate):
  L9: 4 orbits (27+108+216+324 = 675), L10full: 153 orbits (symm.py canon(); invariance check passed).
- stage5c.py: all 15-rules at n=5 via slice cases {6,6,3}, {6,5,4}, {5,5,5}; first pair union taken as a G4 rep,
  lookups in numpy subset indexes of the full L9/L10 lists; mod-p superset; G5 classes; exact decision.
- stage6b.py prepared: 23-test at n=6 with A u C a G5 class rep and B u C all 15-rules through C (7-subset matching).

### [entry 17] 07:36 (+ usage-limit pause until ~09:10) — N(5)=15 and N(6)=24 settled
- stage5c (66 s): triples {6,6,3}: 984, {6,5,4}: 89451, {5,5,5}: 8 (from 41076 rep pairs); 542478 candidate 15-sets,
  12 not rejected mod p, **1 class under G5 = translations x S5**, exact: it is a 15-rule, and it contains the known
  15-rule (positive control).  => the 15-rule at n=5 is unique up to translations and coordinate permutations.
- stage6b (195 s): 23-test at n=6 (N(5)=15 => slices (8,8,7) everywhere; 7-slice + each 8-slice = disjoint 15-rule;
  8-slices overlap <= 1).  WLOG A u C = the class rep; B u C over all 15-rules through C (6435 7-subsets, canonical
  matching + all group maps): 72 placements, all fail the slice filter.  Cross-check without the filter
  (stage6b_nofilter): 6 distinct candidates, all rejected rigorously mod p.  **=> N(6) >= 24, hence N(6) = 24.**
- Box-inequality ILP (entry 15) not needed.  All jobs stopped; none remain (09:14).
- Consequences: N(7) >= ceil(3*24/2) = 36 (open: 36..45).  Balanced 4-block family: n=8 >= 15+54 = 69 > 63,
  n=9 >= 24+90 = 114 > 107, n=10 >= N(7)+144 >= 180 (<= 181 only if N(7) <= 37, i.e. only if an L4 rule exists at m=14).

### [entry 18] 09:20–10:00 — L4 search stopped; combined submission prepared (release/)
- Decision (contributor): stop the L4 search. Conclusion: no L4 for m <= 20 from the balanced 4-block family
  (incl. the derived 8N(m) construction); only open case N(7) <= 38.
- release/ = local clone of the session-1 repo (history a27142c..aa01ebe kept; source folder untouched) + session 2:
  submission/decompositions.json (L3 entries byte-identical + m=14,16,18,20 with exact coefficients),
  submission/report.md (combined; session-1 report kept as report_session1.md), results/new_rules.json, code/,
  exact/ (pipeline + run_all.sh; two large lists not committed, SHA-256 in exact/SHA256SUMS_large.txt),
  verify/ logs, runs/session2/, combined log.md, trace/trajectory_session{1,2}.md.
- Official checker on release/submission: valid, level A, milestone L3, score 33.0, best exponent
  log2(192)/20 = 0.379248125.
- Weight check corrected a draft claim: 45 and 69 have normalised weights in {1, sqrt3} x 12th roots of unity; 120 has
  moduli {1, sqrt3, sqrt7} (phases not multiples of pi/6); 192 has moduli {1, sqrt3, 3}.
- 45 at m=14 equals the product 15 x 3 (not new); 69 and 120 are below all products of smaller entries.
- Trace: export_trace.py + redact_extra.py (unrelated process listings, username fragments, home paths); grep clean
  except public contributor name and placeholder temp paths.
- Clean reproduction of the exact pipeline from the packaged scripts running in exact_repro/ (run_all.sh).
- GitHub (read-only check): da-qing-wa/physics-commons-problem9 does not exist yet; no Problem 9 issue posted.
  Template now has a "Which open part does this address?" field. Nothing posted.
- 10:47 clean reproduction (exact_repro/, packaged scripts, run_all.sh, ~73 min): every count identical
  (N(3)=6, 837, 675, N(5)=15, 17496, 204363, 4/153 orbits, one 15-rule class, N(6)=24, cross-check, controls);
  all output lists byte-identical; SHA-256 of the two large lists match exact/SHA256SUMS_large.txt. No jobs remain.
