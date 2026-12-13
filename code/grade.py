"""For a rule Y and slicing coordinate w: slices g_c = 1/3 + omega^c h (polys on E = other coords).
Find translation gradings (t in Z3^m, delta in {1,2}) with t.S = delta for every monomial S of h."""
import json, sys, itertools, numpy as np
from cub import OM, bins, weights
def slice_h(Y, w):
    c, err = weights(Y); assert err < 1e-9
    m = len(Y[0]) - 1; K = bins(m)
    g = []
    for s in range(3):
        P = [(t[:w] + t[w+1:], ci) for t, ci in zip(Y, c) if t[w] == s]
        if P:
            pts = np.array([p for p, _ in P]); wt = np.array([ci for _, ci in P])
            g.append((OM ** ((K @ pts.T) % 3)) @ wt)
        else: g.append(np.zeros(len(K), complex))
    h = (g[1] - g[0]) / (OM - 1)
    for s in range(3): assert np.allclose(g[s], (np.arange(len(K)) == 0) / 3 + OM ** s * h)
    return h, K
def gradings(h, K):
    m = K.shape[1]; S = K[np.abs(h) > 1e-9]
    out = []
    for t in itertools.product(range(3), repeat=m):
        v = (S @ np.array(t)) % 3
        if len(set(v)) == 1 and v[0] != 0: out.append((t, int(v[0])))
    return out, S
if __name__ == "__main__":
    R = json.load(open(sys.argv[1])); Y = [tuple(t) for t in R[sys.argv[2]]] if len(sys.argv) > 2 else None
    for w in range(len(Y[0])):
        h, K = slice_h(Y, w); gr, S = gradings(h, K)
        print(f"w={w}: |supp h|={len(S)} monomial degrees={sorted(set(S.sum(1)))} gradings={gr[:6]}{'...' if len(gr)>6 else ''} ({len(gr)})")
