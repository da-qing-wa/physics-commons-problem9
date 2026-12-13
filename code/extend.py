"""Extension MILP: from a rule R on n-1 coords build a rule on n coords whose derived rule at z_n = -1 (slice value 0
removed) is exactly R. Lifted points (r, phi(r)), phi in {1,2} binary; weights c = w_r / (1 - omega^phi).
Free slice at value 0: candidate points s in Z_3^{n-1} with binary support y_s.
Usage: extend.py rules.json key timelimit [kmax] [out.json outkey]"""
import numpy as np, sys, json, itertools, time
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, hstack, vstack, identity
from cubature import moment_matrix
OM = np.exp(2j * np.pi / 3)
rules = json.load(open(sys.argv[1])); R = [tuple(t) for t in rules[sys.argv[2]]]
tl = float(sys.argv[3]); kmax = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] != "-" else None
n1 = len(R[0]); n = n1 + 1
pts1, A1 = moment_matrix(n1); idx1 = {tuple(q): i for i, q in enumerate(pts1)}
e1 = np.zeros(A1.shape[0]); e1[0] = 1
w, *_ = np.linalg.lstsq(A1[:, [idx1[r] for r in R]], e1, rcond=None)
pts, A = moment_matrix(n); idx = {tuple(q): i for i, q in enumerate(pts)}
Rn = A.shape[0]
# contributions of lifted points: column for (r, t)
def col(r, t): return A[:, idx[tuple(r) + (t,)]]
V1 = np.array([w[i] / (1 - OM ** 1) * col(r, 1) for i, r in enumerate(R)]).T     # (Rn, |R|)
V2 = np.array([w[i] / (1 - OM ** 2) * col(r, 2) for i, r in enumerate(R)]).T
base = V1.sum(axis=1); D = V2 - V1                                                # contribution = base + D b
cand = [tuple(s) for s in pts1]
Cs = np.array([col(s, 0) for s in cand]).T                                        # (Rn, Nc)
Nc, Nr = len(cand), len(R)
M = 4.0
# variables: [b (Nr), dr (Nc), di (Nc), y (Nc)]
e = np.zeros(Rn); e[0] = 1
rhs = e - base
Aeq_r = np.hstack([D.real, Cs.real, -Cs.imag, np.zeros((Rn, Nc))])
Aeq_i = np.hstack([D.imag, Cs.imag, Cs.real, np.zeros((Rn, Nc))])
Aeq = csr_matrix(np.vstack([Aeq_r, Aeq_i])); beq = np.concatenate([rhs.real, rhs.imag])
I = identity(Nc, format="csr"); Z = csr_matrix((Nc, Nc)); Zb = csr_matrix((Nc, Nr))
Abig = vstack([hstack([Zb, I, Z, -M * I]), hstack([Zb, -I, Z, -M * I]), hstack([Zb, Z, I, -M * I]), hstack([Zb, Z, -I, -M * I])])
cons = [LinearConstraint(Aeq, beq, beq), LinearConstraint(Abig, -np.inf, 0)]
if kmax is not None:
    cons.append(LinearConstraint(np.concatenate([np.zeros(Nr + 2 * Nc), np.ones(Nc)])[None], 0, kmax - Nr))
obj = np.concatenate([np.zeros(Nr + 2 * Nc), np.ones(Nc)])
lb = np.concatenate([np.zeros(Nr), -M * np.ones(2 * Nc), np.zeros(Nc)])
ub = np.concatenate([np.ones(Nr), M * np.ones(2 * Nc), np.ones(Nc)])
integ = np.concatenate([np.ones(Nr), np.zeros(2 * Nc), np.ones(Nc)])
t0 = time.time()
res = milp(obj, constraints=cons, bounds=Bounds(lb, ub), integrality=integ, options={"time_limit": tl, "mip_rel_gap": 0})
if res.x is None:
    print(f"extend {sys.argv[2]} (n={n}): no solution ({res.message}) t={time.time()-t0:.0f}s"); sys.exit()
b = np.round(res.x[:Nr]).astype(int); ysel = np.flatnonzero(res.x[Nr + 2 * Nc:] > 0.5)
T = [tuple(int(v) for v in r) + (1 + int(bi),) for r, bi in zip(R, b)] + [tuple(int(v) for v in cand[j]) + (0,) for j in ysel]
c, *_ = np.linalg.lstsq(A[:, [idx[t] for t in T]], e, rcond=None)
err = np.linalg.norm(A[:, [idx[t] for t in T]] @ c - e)
print(f"extend {sys.argv[2]} (n={n}): size={len(T)} (= {Nr} lifted + {len(ysel)} slice) status={res.status} "
      f"bound={res.mip_dual_bound:.2f} err={err:.1e} t={time.time()-t0:.0f}s", flush=True)
print("  T=" + str(T))
if len(sys.argv) > 6 and err < 1e-9:
    out = json.load(open(sys.argv[5])) if __import__("os").path.exists(sys.argv[5]) else {}
    out[sys.argv[6]] = [list(t) for t in T]; json.dump(out, open(sys.argv[5], "w"))
