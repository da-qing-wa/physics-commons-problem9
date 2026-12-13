"""MILP / reweighted-L1 for cubature rules on Z_3^n restricted to a candidate point set, optionally with a symmetry
group (weights constant on orbits -- valid since the group maps rules to rules when it consists of coordinate perms
and translations; 'g' = perm then translate).  Moment conditions: sum_x c_x omega^{k.x} = [k=0], k binary."""
import numpy as np, itertools, time
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
from scipy.sparse import csr_matrix, identity, hstack, vstack
from cub import OM, bins, pts as allpts

def Q4():
    """union of the three matching planes of K4"""
    S = set()
    for a in range(3):
        for b in range(3):
            S |= {(a, a, b, b), (a, b, a, b), (a, b, b, a)}
    return sorted(S)

def product_sets(*sets):
    return [sum(map(tuple, c), ()) for c in itertools.product(*sets)]

def act(g, p):
    n = len(p); kind, v = g
    if kind == "p": return tuple(p[v[j]] for j in range(n))
    if kind == "t": return tuple((p[j] + v[j]) % 3 for j in range(n))
    P, t = v
    return tuple((p[P[j]] + t[j]) % 3 for j in range(n))

def orbits(cand, gens):
    idx = {p: i for i, p in enumerate(cand)}; seen = -np.ones(len(cand), int); orbs = []
    for i, p0 in enumerate(cand):
        if seen[i] >= 0: continue
        orb = [i]; seen[i] = len(orbs); stack = [p0]; ok = True
        while stack:
            p = stack.pop()
            for g in gens:
                q = act(g, p)
                if q not in idx: ok = False; continue
                j = idx[q]
                if seen[j] < 0: seen[j] = len(orbs); orb.append(j); stack.append(q)
        orbs.append(orb if ok else None)
    return [o for o in orbs if o is not None]   # orbits leaving the candidate set are dropped

def mats(cand):
    P = np.array(cand); n = P.shape[1]; K = bins(n)
    return OM ** ((K @ P.T) % 3)

def solve(cand, gens=(), tl=600, M=4.0, kmax=None, verbose=False, threads=None, target=None):
    A = mats(cand)
    orbs = orbits(cand, list(gens)) if gens else [[i] for i in range(len(cand))]
    B = np.array([A[:, o].sum(axis=1) for o in orbs]).T
    sizes = np.array([len(o) for o in orbs], float); R, N = B.shape
    Aeq = hstack([csr_matrix(np.block([[B.real, -B.imag], [B.imag, B.real]])), csr_matrix((2 * R, N))])
    beq = np.zeros(2 * R); beq[0] = 1.0
    if target is not None: beq = np.r_[np.real(target), np.imag(target)]
    I = identity(N, format="csr"); Z = csr_matrix((N, N))
    Ab = vstack([hstack([I, Z, -M * I]), hstack([-I, Z, -M * I]), hstack([Z, I, -M * I]), hstack([Z, -I, -M * I])])
    cons = [LinearConstraint(Aeq, beq, beq), LinearConstraint(Ab, -np.inf, 0)]
    if kmax is not None: cons.append(LinearConstraint(np.concatenate([np.zeros(2 * N), sizes])[None], 0, kmax))
    obj = np.concatenate([np.zeros(2 * N), sizes])
    lb = np.concatenate([-M * np.ones(2 * N), np.zeros(N)]); ub = np.concatenate([M * np.ones(2 * N), np.ones(N)])
    t = time.time()
    res = milp(obj, constraints=cons, bounds=Bounds(lb, ub), integrality=np.r_[np.zeros(2 * N), np.ones(N)],
               options={"time_limit": tl, "mip_rel_gap": 0, "disp": verbose})
    out = dict(orbits=N, status=res.status, msg=res.message, t=time.time() - t,
               bound=getattr(res, "mip_dual_bound", None))
    if res.x is None: return None, out
    sel = np.flatnonzero(res.x[2 * N:] > 0.5)
    T = sorted(cand[i] for o in sel for i in orbs[o])
    return T, out

def check(T, target=None):
    A = mats(T); e = np.zeros(A.shape[0], complex); e[0] = 1
    if target is not None: e = target
    c, *_ = np.linalg.lstsq(A, e, rcond=None)
    return np.linalg.norm(A @ c - e), c

def prune(T):
    """greedily drop points while the rule stays valid"""
    T = list(T); changed = True
    while changed:
        changed = False
        for i in range(len(T)):
            U = T[:i] + T[i + 1:]
            if check(U)[0] < 1e-9: T = U; changed = True; break
    return T

def l1(cand, iters=8, eps=1e-3, seed=0, gens=()):
    """reweighted L1 (|Re|+|Im|) heuristic; returns pruned support"""
    A = mats(cand); R, N = A.shape
    Aeq = np.block([[A.real, -A.imag], [A.imag, A.real]]); beq = np.zeros(2 * R); beq[0] = 1
    rng = np.random.default_rng(seed); w = 1 + 0.1 * rng.random(N); best = None
    for it in range(iters):
        # vars: u (2N) real/imag parts, s (2N) abs bounds
        Ae = np.hstack([Aeq, np.zeros((2 * R, 2 * N))])
        I2 = np.eye(2 * N)
        Aub = np.block([[I2, -I2], [-I2, -I2]])
        c = np.r_[np.zeros(2 * N), np.r_[w, w]]
        res = linprog(c, A_ub=Aub, b_ub=np.zeros(4 * N), A_eq=Ae, b_eq=beq, bounds=[(None, None)] * (2 * N) + [(0, None)] * (2 * N), method="highs")
        x = res.x[:N] + 1j * res.x[N:2 * N]
        sup = [cand[i] for i in np.flatnonzero(np.abs(x) > 1e-7)]
        sup = prune(sup)
        if best is None or len(sup) < len(best): best = sup
        w = 1 / (np.abs(x) + eps)
    return best

def parse(g):
    k, v = g.split(":")
    if k == "g":
        P, t = v.split("|"); return (k, ([int(x) for x in P.split(",")], [int(x) for x in t.split(",")]))
    return (k, [int(x) for x in v.split(",")])
