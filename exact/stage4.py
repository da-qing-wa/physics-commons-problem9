"""n=4, rigorous: all 9-point rules. Slices along coord 0 are (3,3,3) and every pair of slices projects to a disjoint
6-rule on Z3^3 (slice inequality with N(3)=6). Generate all (A,B,C) and decide each exactly."""
import json, itertools, time
from common import resolve, subsets_index
L6 = [tuple(map(tuple, U)) for U in json.load(open('rules_n3_6.json'))]
idx3 = subsets_index(L6, 3); t = time.time(); cands = set()
for U in L6:
    for A in itertools.combinations(U, 3):
        A = frozenset(A); B = frozenset(U) - A
        CB = set(idx3.get(B, []))
        for C in idx3.get(A, []):
            if C in CB:
                cands.add(tuple(sorted([(0,) + p for p in A] + [(1,) + p for p in B] + [(2,) + p for p in C])))
cands = sorted(cands)
good, ns, nd = resolve(cands, 4, 9)
msg = f"n=4 size 9: |L6|={len(L6)}, candidates {len(cands)}, survivors mod p {ns}, exact 9-rules {len(good)} (dependent-with-e {nd}) ({time.time()-t:.0f}s)"
print(msg); json.dump([list(map(list, S)) for S in good], open('rules_n4_9.json', 'w'))
