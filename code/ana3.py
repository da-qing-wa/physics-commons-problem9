import json, numpy as np, sys
from cub import *
R = json.load(open('../results/rules.json'))
key = sys.argv[1]; p = int(sys.argv[2])
T = [tuple(t) for t in R[key]]; c, err = weights(T)
n = len(T[0]); K = bins(n-1)
def fmt(z):
    if abs(z) < 1e-9: return '0'
    return f"{abs(z):.4f}@{np.angle(z)*6/np.pi:+.1f}"
for s in range(3):
    S = [(t[:p]+t[p+1:], ci) for t, ci in zip(T, c) if t[p] == s]
    P = np.array([t for t, _ in S]); w = np.array([ci for _, ci in S])
    m = mom(P, K) @ w
    print(f"slice {s}: nonzero binary moments:")
    print("   ", {''.join(map(str,k)): fmt(v) for k, v in zip(K, m) if abs(v) > 1e-9})
