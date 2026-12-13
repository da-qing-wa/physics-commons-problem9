import json, numpy as np, itertools, sys
from cub import *
from collections import Counter
R = json.load(open('../results/rules.json')); key=sys.argv[1]
T = [tuple(t) for t in R[key]]; c, _ = weights(T); n = len(T[0]); b = c*3**(n/2)
multi = []
for t, w in zip(T, b):
    multi += [t] * (2 if abs(abs(w)-np.sqrt(3)) < 1e-6 else 1)
print(len(multi))
for A in itertools.combinations(range(n), 2):
    cnt = Counter(tuple(t[a] for a in A) for t in multi)
    print(A, sorted(cnt.items()))
