"""N(n): minimal |T|, T subset of Z_3^n, with e_{empty} in span of moment columns (w^{k.1_S})_S."""
import numpy as np, itertools, sys
OM = np.exp(2j*np.pi/3)

def moment_matrix(n):
    pts = np.array(list(itertools.product(range(3), repeat=n)))       # (3^n, n)
    Ss = np.array(list(itertools.product(range(2), repeat=n)))        # (2^n, n)
    return pts, OM ** ((Ss @ pts.T) % 3)                              # (2^n, 3^n)

def in_span(A, cols, tol=1e-9):
    B = A[:, cols]
    e = np.zeros(A.shape[0]); e[0] = 1
    c, *_ = np.linalg.lstsq(B, e, rcond=None)
    return np.linalg.norm(B @ c - e) < tol, c

if __name__ == "__main__":
    n = int(sys.argv[1]); kmax = int(sys.argv[2])
    pts, A = moment_matrix(n)
    N = len(pts)
    for k in range(1, kmax + 1):
        found = 0
        for rest in itertools.combinations(range(1, N), k - 1):   # translation symmetry: include point 0
            cols = (0,) + rest
            ok, c = in_span(A, list(cols))
            if ok:
                found += 1
                if found <= 3:
                    print(k, [tuple(pts[i]) for i in cols], np.round(c, 4))
        print("size", k, "rules found (containing origin):", found, flush=True)
        if found: break
