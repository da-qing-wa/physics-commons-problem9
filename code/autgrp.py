"""Affine automorphisms x -> s*pi(x)+t (s=+-1) of a rule's point set; also checks weight compatibility.
Usage: autgrp.py file.json [key]"""
import sys, json, itertools, numpy as np
from cub import weights
d = json.load(open(sys.argv[1])); T = [tuple(t) for t in (d[sys.argv[2]] if len(sys.argv) > 2 else d)]
n = len(T[0]); A = np.array(T); S = set(T); c, _ = weights(T); W = {t: c[i] for i, t in enumerate(T)}
out = []
for pi in itertools.permutations(range(n)):
    P = A[:, pi]
    for s in (1, 2):
        Ps = (s * P) % 3; p0 = Ps[0]
        for t in A:
            tt = (t - p0) % 3
            img = (Ps + tt) % 3
            if all(tuple(r) in S for r in img):
                ratios = [W[tuple(r)] / W[T[i]] for i, r in enumerate(img)]
                const = np.allclose(ratios, ratios[0])
                out.append((pi, s, tuple(tt), const))
print(len(out), "automorphisms of the point set;", sum(o[3] for o in out), "with weights mapped up to a common scalar")
from collections import Counter
print(len(out), Counter((o[1], o[3]) for o in out))
json.dump([[list(map(int, o[0])), int(o[1]), [int(v) for v in o[2]], bool(o[3])] for o in out], open(sys.argv[1].replace('.json', '_aut.json'), 'w'))
from collections import Counter
print(Counter((o[1], o[3]) for o in out))
