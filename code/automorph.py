"""Automorphisms of a rule T in Z_3^n under x -> s*P(x) + v (P coordinate perm, s=+-1, v translation)."""
import numpy as np, itertools, json, sys
T = [tuple(t) for t in json.load(open(sys.argv[1]))[sys.argv[2]]]
n = len(T[0]); Ts = set(T); auts = []
for P in itertools.permutations(range(n)):
    for s in (1, 2):
        imgs = [tuple((s * t[P[j]]) % 3 for j in range(n)) for t in T]
        base = imgs[0]
        for t0 in T:                                   # translation must map imgs[0] to some t0
            v = tuple((t0[j] - base[j]) % 3 for j in range(n))
            if all(tuple((x[j] + v[j]) % 3 for j in range(n)) in Ts for x in imgs):
                auts.append((P, s, v))
print("automorphism group order:", len(auts))
for a in auts: print(a)
