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
