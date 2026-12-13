"""General restricted-rank MILP: sites with alphabets of stabilizer states (vectors in the F basis of the site).
Target: (F-basis e_0) on every site. Column for a point = kron of the chosen alphabet vectors."""
import numpy as np, itertools, sys, time
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack, csr_matrix
from stab import *
from stabenum import all_vectors
from coset import fbasis_matrix
from rules import PAIR

def single_alphabet():
    V, A = all_vectors(1)                      # 6 states
    M = fbasis_matrix(1)
    return [(1, a, M @ v / np.linalg.norm(v)) for v, a in zip(V, A)]

def pairghz_alphabet():
    M = fbasis_matrix(2)
    out = []
    for a in PAIR:
        v = anf_to_vec(2, *a); f = M @ v / np.linalg.norm(v)
        out.append((2, a, f[[0, 3]]))           # logical coords (FF, F⊥F⊥)
    return out

def sympair_alphabet():
    """2-qubit stabilizer states in the symmetric subspace; F-basis coords (FF, (FF'+F'F)/sqrt2, F'F')."""
    V, A = all_vectors(2); M = fbasis_matrix(2)
    out = []
    for v, a in zip(V, A):
        f = M @ v / np.linalg.norm(v)
        if abs(f[1] - f[2]) < 1e-9:
            out.append((2, a, np.array([f[0], np.sqrt(2) * f[1], f[3]])))
    return out

def pair_alphabet():
    V, A = all_vectors(2); M = fbasis_matrix(2)
    return [(2, a, M @ v / np.linalg.norm(v)) for v, a in zip(V, A)]

def build(sites):
    """sites: list of alphabets. Returns (points list of index tuples, column matrix)."""
    pts = list(itertools.product(*[range(len(al)) for al in sites]))
    cols = []
    for p in pts:
        v = np.array([1.0 + 0j])
        for al, i in zip(sites, p):
            v = np.kron(al[i][2], v)
        cols.append(v)
    return pts, np.array(cols).T

def milp_rank(A, M=4.0, time_limit=600, fix=None, kmax=None):
    R, N = A.shape
    Ar, Ai = A.real, A.imag
    Aeq = hstack([csr_matrix(np.block([[Ar, -Ai], [Ai, Ar]])), csr_matrix((2 * R, N))])
    beq = np.zeros(2 * R); beq[0] = 1.0
    I = identity(N, format="csr"); Zs = csr_matrix((N, N))
    Abig = vstack([hstack([I, Zs, -M * I]), hstack([-I, Zs, -M * I]), hstack([Zs, I, -M * I]), hstack([Zs, -I, -M * I])])
    cons = [LinearConstraint(Aeq, beq, beq), LinearConstraint(Abig, -np.inf, 0)]
    lb = np.concatenate([-M * np.ones(2 * N), np.zeros(N)]); ub = np.concatenate([M * np.ones(2 * N), np.ones(N)])
    if fix is not None: lb[2 * N + fix] = 1
    obj = np.concatenate([np.zeros(2 * N), np.ones(N)])
    res = milp(obj, constraints=cons, bounds=Bounds(lb, ub), integrality=np.concatenate([np.zeros(2 * N), np.ones(N)]),
               options={"time_limit": time_limit, "mip_rel_gap": 0})
    if res.x is None: return None, res
    T = np.flatnonzero(res.x[2 * N:] > 0.5)
    e = np.zeros(R); e[0] = 1
    c, *_ = np.linalg.lstsq(A[:, T], e, rcond=None)
    return (T, np.linalg.norm(A[:, T] @ c - e), c), res

def states_for(sites, pts, T):
    out = []
    for i in T:
        parts = [(al[j][0], al[j][1]) for al, j in zip(sites, pts[i])]
        from rules import product_anf
        out.append(product_anf(parts))
    return out

if __name__ == "__main__":
    spec = sys.argv[1]           # e.g. "PPS" = pair-GHZ, pair-GHZ, single ; "G" = general pair (60 states)
    tl = float(sys.argv[2])
    al = {"P": pairghz_alphabet(), "S": single_alphabet(), "G": pair_alphabet(), "Y": sympair_alphabet()}
    sites = [al[ch] for ch in spec]
    m = sum(s[0][0] for s in sites)
    t = time.time()
    pts, A = build(sites)
    out, res = milp_rank(A, time_limit=tl)
    if out is None:
        print(spec, "m", m, "points", len(pts), "no solution", res.status, res.message); sys.exit()
    T, err, c = out
    st = states_for(sites, pts, T)
    ok, r, _ = check_vectors(m, [anf_to_vec(m, *a) for a in st])
    print(f"{spec} m={m} points={len(pts)} rank={len(T)} status={res.status} bound={res.mip_dual_bound:.3f} "
          f"err={err:.1e} full-check={ok} ({r:.1e}) gamma={np.log2(len(T))/m:.4f} t={time.time()-t:.0f}s", flush=True)
