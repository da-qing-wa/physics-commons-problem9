"""Rigorous non-membership test: rank_p([A_S | e]) == |S|+1  =>  e not in span over Q(omega)  (no rule on S).
p = 2^31-1 (= 1 mod 3), omega_p = 7^((p-1)/3) (7 is a primitive root)."""
import ctypes, itertools, os, numpy as np
P = 2**31 - 1; W = pow(7, (P - 1) // 3, P); assert W != 1 and pow(W, 3, P) == 1
_lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), "librankp.so"))
def points(n): return [tuple(p) for p in itertools.product(range(3), repeat=n)]
def table(n):
    K = np.array(list(itertools.product((0, 1), repeat=n))); X = np.array(points(n))
    E = (K @ X.T) % 3; Wp = np.array([1, W, W * W % P], dtype=np.uint64)
    return np.ascontiguousarray(Wp[E].astype(np.uint32))
def ranks(tab, idx):
    idx = np.ascontiguousarray(np.asarray(idx, dtype=np.int32)); B, k = idx.shape
    out = np.zeros(B, dtype=np.int32)
    _lib.rank_batch(ctypes.c_uint64(P), ctypes.c_int(tab.shape[0]), ctypes.c_int(tab.shape[1]),
                    tab.ctypes.data_as(ctypes.c_void_p), ctypes.c_int(k), idx.ctypes.data_as(ctypes.c_void_p),
                    ctypes.c_long(B), out.ctypes.data_as(ctypes.c_void_p))
    return out
def maybe_rule(tab, idx):
    """True where NOT rigorously excluded (rank of [A|e] < k+1)."""
    idx = np.asarray(idx); return ranks(tab, idx) < idx.shape[1] + 1
