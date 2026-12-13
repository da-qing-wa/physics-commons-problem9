import itertools, numpy as np
from rankp import table, points, maybe_rule
from qw import classify
def resolve(cands, n, k, batch=200000):
    """cands: list of k-tuples of points (n coords). Returns exact list of supports with independent columns and e in
    span, plus counts. Rejection mod p is rigorous; survivors are decided exactly over Q(omega)."""
    tab = table(n); ix = {p: i for i, p in enumerate(points(n))}
    good, nsurv, ndep = [], 0, 0
    for s in range(0, len(cands), batch):
        chunk = cands[s:s + batch]
        I = np.array([[ix[p] for p in S] for S in chunk], dtype=np.int32)
        m = maybe_rule(tab, I)
        for j in np.flatnonzero(m):
            nsurv += 1; rA, ins = classify(list(chunk[j]), n)
            if ins and rA == k: good.append(tuple(sorted(chunk[j])))
            elif ins: ndep += 1
    return sorted(set(good)), nsurv, ndep
def subsets_index(rules, t):
    """map t-subset -> list of complements (as frozensets) over rules"""
    d = {}
    for U in rules:
        for T in itertools.combinations(U, t):
            d.setdefault(frozenset(T), []).append(frozenset(U) - frozenset(T))
    return d
from qw import full_rule
def resolve_full(cands, n, batch=200000):
    """supports carrying a rule with all weights nonzero (exact); mod-p rejection used only when rank[A|e] = k+1."""
    tab = table(n); ix = {p: i for i, p in enumerate(points(n))}; good = []; ns = 0
    for s in range(0, len(cands), batch):
        chunk = cands[s:s + batch]; k = len(chunk[0])
        I = np.array([[ix[p] for p in S] for S in chunk], dtype=np.int32)
        for j in np.flatnonzero(maybe_rule(tab, I)):
            ns += 1
            if full_rule(list(chunk[j]), n): good.append(tuple(sorted(chunk[j])))
    return sorted(set(good)), ns
