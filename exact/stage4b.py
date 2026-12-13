"""n=4: all 10-point sets carrying a rule with all weights nonzero.  Slice inequality (N(3)=6): slices {4,3,3} or
{4,4,2}.  Pair unions: (3,3),(4,2): disjoint 6-rules; (4,3): a 6-rule (overlap 1) or a 7-point full rule (disjoint)."""
import json, itertools, time
from common import resolve_full, subsets_index
L6 = [tuple(map(tuple, U)) for U in json.load(open('rules_n3_6.json'))]
L7 = [tuple(map(tuple, U)) for U in json.load(open('rules_n3_7full.json'))]
i6_3, i6_2 = subsets_index(L6, 3), subsets_index(L6, 2); i7_3 = subsets_index(L7, 3)
def cand4(T):   # 4-sets X with X u T a 7-full (disjoint) or a 6-rule with |X ^ T| = 1
    out = set(i7_3.get(T, []))
    for R in i6_3.get(T, []):
        for t in T: out.add(R | {t})
    return out
t0 = time.time(); trip = set()
for U in L6:                                   # {4,3,3}
    for Y in itertools.combinations(U, 3):
        Y = frozenset(Y); Zs = frozenset(U) - Y
        for X in cand4(Y) & cand4(Zs):
            trip.add((X, Y, Zs))
for Z, comps in i6_2.items():                  # {4,4,2}
    for X in comps:
        for Y in comps:
            trip.add((X, Y, Z))
cands = set()
for tr in trip:
    for perm in itertools.permutations(range(3)):
        S = [(perm[r],) + p for r in range(3) for p in tr[r]]
        if len(S) == 10: cands.add(tuple(sorted(S)))
cands = sorted(cands)
good, ns = resolve_full(cands, 4)
print(f"n=4 size 10 full rules: |L7full|={len(L7)}, triples {len(trip)}, candidates {len(cands)}, not rejected mod p {ns}, full rules {len(good)} ({time.time()-t0:.0f}s)")
json.dump([list(map(list, S)) for S in good], open('rules_n4_10full.json', 'w'))
