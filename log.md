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
