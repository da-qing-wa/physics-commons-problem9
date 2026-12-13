"""Core helpers for cubature rules on Z_3^n (points x, tau = omega^x).
A rule: weights c on points with sum_x c_x omega^{k.x} = [k=0] for all binary k."""
import numpy as np, itertools
OM = np.exp(2j*np.pi/3)
def pts(n): return np.array(list(itertools.product(range(3), repeat=n)))
def bins(n): return np.array(list(itertools.product(range(2), repeat=n)))
def mom(T, K=None):
    T = np.array(T); n = T.shape[1]
    K = bins(n) if K is None else np.array(K)
    return OM ** ((K @ T.T) % 3)
def weights(T):
    A = mom(T); e = np.zeros(A.shape[0]); e[0] = 1
    c, *_ = np.linalg.lstsq(A, e, rcond=None)
    return c, np.linalg.norm(A @ c - e)
def fourier(T, c):
    """full Fourier transform hat mu(k) for all k in Z_3^n"""
    T = np.array(T); n = T.shape[1]; K = pts(n)
    return K, (OM ** ((K @ T.T) % 3)) @ c
