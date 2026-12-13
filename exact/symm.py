"""Symmetry tools: point codes, canonical forms under G_n = translations x coordinate permutations (no negation),
numpy-sorted subset indexes."""
import itertools, numpy as np
def code(P, n): return np.asarray(P) @ (3 ** np.arange(n))
def decode(c, n): return np.stack([(np.asarray(c) // 3 ** i) % 3 for i in range(n)], -1)
def canon(sets, n, chunk=4000):
    """sets: int array (B, k) of point codes.  Returns canonical sorted code tuples (B, k): min over all g in G_n of
    sorted(g(S)); enough to try translations moving a point of S to the origin, times all permutations."""
    sets = np.asarray(sets); B, k = sets.shape; perms = np.array(list(itertools.permutations(range(n)))); w = 3 ** np.arange(n)
    out = np.empty((B, k), np.int64)
    for s in range(0, B, chunk):
        X = decode(sets[s:s + chunk], n)                      # (b,k,n)
        b = X.shape[0]; best = None
        for j in range(k):
            Y = (X - X[:, j:j + 1, :]) % 3                     # translate point j to origin
            Yp = Y[:, :, perms]                                 # (b,k,P,n)
            C = np.sort((Yp * w).sum(-1), axis=1)               # (b,k,P) sorted over points
            C = np.transpose(C, (0, 2, 1))                      # (b,P,k)
            # lexicographic min over P
            idx = np.lexsort(C.transpose(2, 0, 1)[::-1], axis=-1)[:, 0] if False else None
            Cm = min_lex(C)
            best = Cm if best is None else np.where(lex_less(Cm, best)[:, None], Cm, best)
        out[s:s + b] = best
    return out
def min_lex(C):  # C (b,P,k) -> (b,k) lexicographic min over axis 1
    b, Pn, k = C.shape; keep = np.ones((b, Pn), bool)
    for j in range(k):
        v = np.where(keep, C[:, :, j], np.iinfo(np.int64).max); m = v.min(1, keepdims=True); keep &= (v == m)
    return C[np.arange(b), keep.argmax(1)]
def lex_less(a, b):
    d = a != b; first = d.argmax(1); r = np.arange(len(a)); return d.any(1) & (a[r, first] < b[r, first])
class SubIndex:
    """index of the t-subsets of a family of k-sets (codes, base 'base') -> family ids"""
    def __init__(self, fam, t, base):
        fam = np.sort(np.asarray(fam), 1); k = fam.shape[1]; comb = np.array(list(itertools.combinations(range(k), t)))
        w = base ** np.arange(t, dtype=np.int64)
        keys = (fam[:, comb] * w).sum(-1).ravel(); ids = np.repeat(np.arange(len(fam)), len(comb))
        o = np.argsort(keys, kind='stable'); self.keys, self.ids, self.w, self.fam = keys[o], ids[o], w, fam
    def lookup(self, T):
        key = int((np.sort(np.asarray(T)) * self.w).sum()); lo, hi = np.searchsorted(self.keys, [key, key + 1])
        return self.ids[lo:hi]
