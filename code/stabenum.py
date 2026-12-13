"""Exhaustive enumeration of stabilizer states (ANF) for small m."""
import itertools
import numpy as np


def rref_subspaces(m, k):
    """All k-dim subspaces of GF(2)^m as reduced bases (lists of ints)."""
    out = []
    for piv in itertools.combinations(range(m), k):
        # basis vector a has pivot piv[a]; free positions: non-pivot positions below piv[a]
        frees = [[p for p in range(piv[a]) if p not in piv] for a in range(k)]
        for choice in itertools.product(*[range(1 << len(f)) for f in frees]):
            basis = []
            for a in range(k):
                v = 1 << piv[a]
                for i, p in enumerate(frees[a]):
                    if (choice[a] >> i) & 1:
                        v |= 1 << p
                basis.append(v)
            out.append((piv, basis))
    return out


def cosets(m, piv):
    mask = sum(1 << p for p in piv)
    return [x for x in range(1 << m) if not (x & mask)]


def all_anf(m):
    """Yield (shift, basis, d, Q) for every stabilizer state on m qubits (each exactly once, up to scalar)."""
    for k in range(m + 1):
        pairs = list(itertools.combinations(range(k), 2))
        for piv, basis in rref_subspaces(m, k):
            for shift in cosets(m, piv):
                for d in itertools.product(range(4), repeat=k):
                    for qm in range(1 << len(pairs)):
                        Q = [pairs[i] for i in range(len(pairs)) if (qm >> i) & 1]
                        yield shift, basis, list(d), Q


def all_vectors(m):
    """Array (N, 2^m) of all stabilizer states (unnormalised ANF vectors), built vectorised per (subspace, shift)."""
    vecs = []
    anfs = []
    for k in range(m + 1):
        pairs = list(itertools.combinations(range(k), 2))
        U = np.array([[(u >> a) & 1 for a in range(k)] for u in range(1 << k)], dtype=np.int64).reshape(1 << k, k)
        D = np.array(list(itertools.product(range(4), repeat=k)), dtype=np.int64).reshape(4 ** k, k)    # (4^k, k)
        QQ = np.array([[(qm >> i) & 1 for i in range(len(pairs))] for qm in range(1 << len(pairs))],
                      dtype=np.int64).reshape(1 << len(pairs), len(pairs))
        PU = np.array([[U[u, a] * U[u, b] for (a, b) in pairs] for u in range(1 << k)],
                      dtype=np.int64).reshape(1 << k, len(pairs))
        lin = D @ U.T                       # (4^k, 2^k)
        quad = 2 * (QQ @ PU.T)              # (2^q, 2^k)
        ph = (lin[:, None, :] + quad[None, :, :]) % 4       # (4^k, 2^q, 2^k)
        amp = (1j ** ph).reshape(-1, 1 << k)
        dq = [(list(d), [pairs[i] for i in range(len(pairs)) if (qm >> i) & 1])
              for d in itertools.product(range(4), repeat=k) for qm in range(1 << len(pairs))]
        for piv, basis in rref_subspaces(m, k):
            span = np.zeros(1 << k, dtype=np.int64)
            for u in range(1 << k):
                x = 0
                for a in range(k):
                    if (u >> a) & 1:
                        x ^= basis[a]
                span[u] = x
            for shift in cosets(m, piv):
                V = np.zeros((amp.shape[0], 1 << m), dtype=complex)
                V[:, span ^ shift] = amp
                vecs.append(V)
                anfs.extend((shift, basis, d, Q) for d, Q in dq)
    return np.concatenate(vecs), anfs


if __name__ == "__main__":
    for m in range(1, 5):
        V, A = all_vectors(m)
        print(m, len(V))
