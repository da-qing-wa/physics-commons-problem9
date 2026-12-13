"""4-block atoms: S(k,e) = the two points of plane M_k with values {a,b} = Z3\{e} (a on the pair containing 0),
C(c) = constant point. Linear algebra of their moment vectors (over binary S subset of {0,1,2,3})."""
import numpy as np, itertools, sympy as sp
from cub import OM, bins
M = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]
def plane_pt(k, a, b):
    x = [0]*4
    for i in M[k][0]: x[i] = a
    for i in M[k][1]: x[i] = b
    return tuple(x)
def atoms():
    A = {}
    for k in range(3):
        for e in range(3):
            a, b = [v for v in range(3) if v != e]
            A[('S', k, e)] = [plane_pt(k, a, b), plane_pt(k, b, a)]
    for c in range(3): A[('C', c)] = [(c,)*4]
    return A
K = bins(4)
def vec(points, w=None):
    P = np.array(points); w = np.ones(len(P)) if w is None else w
    return (OM ** ((K @ P.T) % 3)) @ w
if __name__ == "__main__":
    A = atoms(); names = list(A)
    Mat = np.array([vec(A[a]) for a in names]).T     # 16 x 12
    print('rank', np.linalg.matrix_rank(Mat, tol=1e-9))
    e = np.zeros(16); e[0] = 1
    # null space
    u, s, vh = np.linalg.svd(Mat); null = vh[np.sum(s > 1e-9):].conj().T
    print('kernel dim', null.shape[1])
    for j in range(null.shape[1]):
        v = null[:, j]; v = v / v[np.argmax(np.abs(v))]
        print('  rel:', {names[i]: np.round(v[i], 3) for i in range(12) if abs(v[i]) > 1e-9})
    # which subsets S are 'covered': rows
    for i, k in enumerate(K):
        print(''.join(map(str, k)), np.round(Mat[i], 2))
