import json, numpy as np, sys
from cub import *
from collections import defaultdict
R = json.load(open('../results/rules.json'))
key = sys.argv[1]; blk = int(sys.argv[2])
T = [tuple(t) for t in R[key]]; c, err = weights(T); n = len(T[0])
g = defaultdict(list)
for t, ci in zip(T, c):
    g[t[:blk]].append((t[blk:], ci*3**(n/2)))
def cls(p):
    p = np.array(p)
    if len(set(p)) == 1: return 'const'
    return 'other'
for pre in sorted(g):
    print(pre, [ (s, f"{abs(w):.2f}@{np.angle(w)*6/np.pi:+.0f}") for s, w in g[pre]])
