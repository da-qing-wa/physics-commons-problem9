import json, numpy as np, sys
from cub import *
R = json.load(open('../results/rules.json'))
key = sys.argv[1]; p = int(sys.argv[2])
T = [tuple(t) for t in R[key]]; c, err = weights(T)
n = len(T[0])
for s in range(3):
    S = [(t, ci) for t, ci in zip(T, c) if t[p] == s]
    print(f"slice x{p}={s}: {len(S)}")
    for t, ci in S:
        print("   ", t[:p]+t[p+1:], np.round(ci*3**(n/2), 4), f"|.|={abs(ci)*3**(n/2):.3f} arg={np.angle(ci)*6/np.pi:.2f}pi/6")
    # constant coordinates in slice
    P = np.array([t[:p]+t[p+1:] for t, _ in S])
    print("    per-coord value counts:", [np.bincount(P[:, j], minlength=3).tolist() for j in range(n-1)])
