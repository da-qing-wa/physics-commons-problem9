"""MILP (HiGHS) for minimal cubature rules on mu_3^n: min sum y s.t. A c = e_0, |Re c|,|Im c| <= M y, y_origin = 1."""
import numpy as np, sys, time
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix, hstack, vstack, identity
from cubature import moment_matrix

def solve(n, M=4.0, time_limit=600, kmax=None, fix=(0,), extra_rows=None, verbose=False):
    pts, A = moment_matrix(n)
    N = len(pts); R = A.shape[0]
    # variables: x = [cr (N), ci (N), y (N)]
    Ar, Ai = A.real, A.imag
    # complex equation A c = e: real part Ar cr - Ai ci = e, imag part Ai cr + Ar ci = 0
    Z = np.zeros((R, N))
    Aeq = np.block([[Ar, -Ai, Z], [Ai, Ar, Z]])
    beq = np.zeros(2 * R); beq[0] = 1.0
    I = np.eye(N)
    Abig = np.block([[I, Z[:0].reshape(0, N) if False else np.zeros((N, N)), -M * I],
                     [-I, np.zeros((N, N)), -M * I],
                     [np.zeros((N, N)), I, -M * I],
                     [np.zeros((N, N)), -I, -M * I]])
    cons = [LinearConstraint(csr_matrix(Aeq), beq, beq),
            LinearConstraint(csr_matrix(Abig), -np.inf, 0)]
    if kmax is not None:
        row = np.concatenate([np.zeros(2 * N), np.ones(N)])
        cons.append(LinearConstraint(row[None], 0, kmax))
    lb = np.concatenate([-M * np.ones(2 * N), np.zeros(N)])
    ub = np.concatenate([M * np.ones(2 * N), np.ones(N)])
    for f in fix: lb[2 * N + f] = 1
    obj = np.concatenate([np.zeros(2 * N), np.ones(N)])
    integrality = np.concatenate([np.zeros(2 * N), np.ones(N)])
    t = time.time()
    res = milp(obj, constraints=cons, bounds=Bounds(lb, ub), integrality=integrality,
               options={"time_limit": time_limit, "disp": verbose, "mip_rel_gap": 0})
    if res.x is None:
        return None, res, pts, A
    y = res.x[2 * N:]
    T = np.flatnonzero(y > 0.5)
    c, *_ = np.linalg.lstsq(A[:, T], np.eye(R)[0], rcond=None)
    err = np.linalg.norm(A[:, T] @ c - np.eye(R)[0])
    print(f"n={n} status={res.status} obj={res.fun} |T|={len(T)} lstsq_err={err:.2e} bound={getattr(res,'mip_dual_bound',None)} time={time.time()-t:.1f}s", flush=True)
    return T, res, pts, A

if __name__ == "__main__":
    n = int(sys.argv[1]); tl = float(sys.argv[2]); M = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
    T, res, pts, A = solve(n, M=M, time_limit=tl, verbose=False)
    if T is not None:
        print([tuple(int(v) for v in pts[i]) for i in T])
