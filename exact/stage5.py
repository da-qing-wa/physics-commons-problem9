"""n=5, rigorous: is there a 14-point rule?  Slice inequality (N(4)=9): in every coordinate the slices are (5,5,4)
and the 4-slice C with either 5-slice projects to a disjoint 9-rule on Z3^4; the two 5-slices overlap in <= 1 point
(their union supports a rule). Translation along coord 0 puts C at value 2; A at 0, B at 1 (ordered pairs).
Necessary filter before the exact test: slice sizes {5,5,4} in every coordinate."""
import json, itertools, time, sys
from collections import Counter
from common import resolve, subsets_index
L9 = [tuple(map(tuple, U)) for U in json.load(open('rules_n4_9.json'))]
idx4 = subsets_index(L9, 4); t = time.time()
cands = []; npairs = 0; nfilt = 0
for C, comps in idx4.items():
    comps = sorted(set(comps), key=sorted)
    for A in comps:
        for B in comps:
            if len(A & B) > 1: continue
            npairs += 1
            S = [(0,) + p for p in A] + [(1,) + p for p in B] + [(2,) + p for p in C]
            if len(set(S)) != 14: continue
            ok = all(sorted(Counter(x[q] for x in S).values()) == [4, 5, 5] and len(Counter(x[q] for x in S)) == 3 for q in range(1, 5))
            if not ok: nfilt += 1; continue
            cands.append(tuple(sorted(S)))
cands = sorted(set(cands))
print(f"4-subsets C: {len(idx4)}, ordered pairs (A,B) with |A^B|<=1: {npairs}, removed by slice filter: {nfilt}, candidates: {len(cands)} ({time.time()-t:.0f}s)", flush=True)
good, ns, nd = resolve(cands, 5, 14)
print(f"n=5 size 14: survivors mod p {ns}, exact 14-rules {len(good)}, dependent-with-e {nd} ({time.time()-t:.0f}s)")
json.dump([list(map(list, S)) for S in good], open('rules_n5_14.json', 'w'))
