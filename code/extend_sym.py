"""Symmetry-reduced extension MILP (see extend.py). Group generators act on the first n-1 coordinates (cub_sym syntax),
the new coordinate is fixed. Lift choices constant on orbits of R; slice weights constant on candidate orbits.
Usage: extend_sym.py rules.json key timelimit out.json outkey gen1 gen2 ..."""
import numpy as np, sys, json, time
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, hstack, vstack, identity
from cubature import moment_matrix
from cub_sym import orbits, parse
OM = np.exp(2j * np.pi / 3)
rules = json.load(open(sys.argv[1])); R = [tuple(t) for t in rules[sys.argv[2]]]
tl = float(sys.argv[3]); outf, outk = sys.argv[4], sys.argv[5]; gens = [parse(g) for g in sys.argv[6:]]
n1 = len(R[0]); n = n1 + 1
pts1, A1 = moment_matrix(n1); idx1 = {tuple(q): i for i, q in enumerate(pts1)}
e1 = np.zeros(A1.shape[0]); e1[0] = 1
w, *_ = np.linalg.lstsq(A1[:, [idx1[r] for r in R]], e1, rcond=None)
wmap = {r: w[i] for i, r in enumerate(R)}
orbs1 = orbits(pts1, gens)
Rset = set(R)
Rorbs = [[tuple(pts1[i]) for i in o] for o in orbs1 if tuple(pts1[o[0]]) in Rset]
assert sum(len(o) for o in Rorbs) == len(R), "R is not invariant under the given group"
corbs = [[tuple(pts1[i]) for i in o] for o in orbs1]
pts, A = moment_matrix(n); idx = {tuple(q): i for i, q in enumerate(pts)}
Rn = A.shape[0]
col = lambda r, t: A[:, idx[tuple(r) + (t,)]]
V1 = np.array([sum(wmap[r] / (1 - OM) * col(r, 1) for r in o) for o in Rorbs]).T
V2 = np.array([sum(wmap[r] / (1 - OM ** 2) * col(r, 2) for r in o) for o in Rorbs]).T
base = V1.sum(axis=1); D = V2 - V1
Cs = np.array([sum(col(s, 0) for s in o) for o in corbs]).T
sizes = np.array([len(o) for o in corbs], float)
Nc, Nr = len(corbs), len(Rorbs)
M = 4.0
e = np.zeros(Rn); e[0] = 1; rhs = e - base
Aeq = csr_matrix(np.vstack([np.hstack([D.real, Cs.real, -Cs.imag, np.zeros((Rn, Nc))]),
                            np.hstack([D.imag, Cs.imag, Cs.real, np.zeros((Rn, Nc))])]))
beq = np.concatenate([rhs.real, rhs.imag])
I = identity(Nc, format="csr"); Z = csr_matrix((Nc, Nc)); Zb = csr_matrix((Nc, Nr))
Abig = vstack([hstack([Zb, I, Z, -M * I]), hstack([Zb, -I, Z, -M * I]), hstack([Zb, Z, I, -M * I]), hstack([Zb, Z, -I, -M * I])])
cons = [LinearConstraint(Aeq, beq, beq), LinearConstraint(Abig, -np.inf, 0)]
obj = np.concatenate([np.zeros(Nr + 2 * Nc), sizes])
lb = np.concatenate([np.zeros(Nr), -M * np.ones(2 * Nc), np.zeros(Nc)])
ub = np.concatenate([np.ones(Nr), M * np.ones(2 * Nc), np.ones(Nc)])
integ = np.concatenate([np.ones(Nr), np.zeros(2 * Nc), np.ones(Nc)])
t0 = time.time()
res = milp(obj, constraints=cons, bounds=Bounds(lb, ub), integrality=integ, options={"time_limit": tl, "mip_rel_gap": 0})
if res.x is None:
    print(f"extend_sym {sys.argv[2]} (n={n}, R-orbits {Nr}, cand-orbits {Nc}): no solution ({res.message}) t={time.time()-t0:.0f}s"); sys.exit()
b = np.round(res.x[:Nr]).astype(int); ysel = np.flatnonzero(res.x[Nr + 2 * Nc:] > 0.5)
T = [tuple(int(v) for v in r) + (1 + int(bi),) for o, bi in zip(Rorbs, b) for r in o] + \
    [tuple(int(v) for v in s) + (0,) for j in ysel for s in corbs[j]]
c, *_ = np.linalg.lstsq(A[:, [idx[t] for t in T]], e, rcond=None)
err = np.linalg.norm(A[:, [idx[t] for t in T]] @ c - e)
print(f"extend_sym {sys.argv[2]} (n={n}, R-orbits {Nr}, cand-orbits {Nc}): size={len(T)} (= {len(R)} lifted + "
      f"{len(T)-len(R)} slice) status={res.status} bound={res.mip_dual_bound:.2f} err={err:.1e} t={time.time()-t0:.0f}s", flush=True)
print("  T=" + str(T))
if err < 1e-9:
    import os
    out = json.load(open(outf)) if os.path.exists(outf) else {}
    out[outk] = [list(t) for t in T]; json.dump(out, open(outf, "w"))
