"""C-coset problem: find stabilizer states whose F-basis components vanish on X = {x != 0, |x| = 0 mod 3}."""
import numpy as np, sys
from stab import *
from stabenum import all_vectors

def fbasis_matrix(m):
    f = np.array([1, W]); f = f / np.linalg.norm(f)
    fp = np.array([-np.conj(W), 1]); fp = fp / np.linalg.norm(fp)
    V1 = np.array([f, fp]).conj()        # rows: <F|, <F⊥|
    M = np.array([[1]], complex)
    for _ in range(m):
        M = np.kron(V1, M)               # qubit j = bit j: later kron factors are lower bits -> put new on left
    return M

if __name__ == "__main__":
    m = int(sys.argv[1])
    M = fbasis_matrix(m)
    pc = popcount_array(m)
    X = np.flatnonzero((pc % 3 == 0) & (pc > 0))
    V, A = all_vectors(m)
    Vn = V / np.linalg.norm(V, axis=1, keepdims=True)
    G = Vn @ M.T
    assert np.allclose(np.abs(face(m) @ M.T / np.linalg.norm(face(m)))[0], 1)
    res = np.linalg.norm(G[:, X], axis=1)
    ok = np.flatnonzero((res < 1e-9) & (np.abs(G[:, 0]) > 1e-9))
    print("m", m, "states", len(V), "|X|", len(X), "r'=1 hits", len(ok), "min |X-part|", res.min())
    for i in ok[:5]: print("  ", A[i], abs(G[i, 0]))
