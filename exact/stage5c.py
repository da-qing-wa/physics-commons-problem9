"""n=5: all 15-rules up to G5 = translations x S5.  Slices along coord 0: {6,6,3}, {6,5,4}, {5,5,5} (N(4)=9).
Pairs with sizes summing to 9: disjoint 9-rule; to 10: 9-rule with overlap 1 or disjoint 10-point full rule.
The 'first' pair union is taken up to G4 (translations x S4 on coords 1-4, which fix coord 0): orbit reps only.
All slice-value assignments.  Survivors of the rigorous mod-p test form a superset; then G5-canonical reps,
decided exactly over Q(omega)."""
import json, itertools, time, numpy as np
from symm import code, decode, canon, SubIndex
from rankp import table, maybe_rule
from qw import classify
t0 = time.time()
L9, L10 = np.load('L9.npy'), np.load('L10.npy'); R9, R10 = np.load('L9_reps.npy'), np.load('L10_reps.npy')
I9 = {t: SubIndex(L9, t, 81) for t in (3, 4, 5)}
def comps(idx, fam, T):
    return [frozenset(fam[i].tolist()) - frozenset(T) for i in idx.lookup(sorted(T))]
def cand(T, size, I10):   # |X| = size, |X|+|T| = 10
    T = frozenset(T); out = set()
    for X in comps(I10, L10, T):
        if len(X) == size: out.add(X)
    for R in comps(I9[len(T)], L9, T):
        for x in T: out.add(R | {x})
    return out
trip = set()
for U in R9:                                     # {6,6,3}: A u C a 9-rule rep
    U = frozenset(U.tolist())
    for C in itertools.combinations(sorted(U), 3):
        C = frozenset(C); A = U - C
        for B in comps(I9[3], L9, C):
            if B != A: trip.add((A, B, C))
n1 = len(trip); print('663 triples', n1, f'{time.time()-t0:.0f}s', flush=True)
I10 = SubIndex(L10, 4, 81)
for U in R9:                                     # {6,5,4}: Y(5) u Z(4) a 9-rule rep
    U = frozenset(U.tolist())
    for Z in itertools.combinations(sorted(U), 4):
        Z = frozenset(Z); Y = U - Z
        for X in cand(Z, 6, I10):
            if len(X & Y) <= 2: trip.add((X, Y, Z))
n2 = len(trip) - n1; print('654 triples', n2, f'{time.time()-t0:.0f}s', flush=True)
del I10; I10 = SubIndex(L10, 5, 81)
pairs = set()
for U in R9:
    U = sorted(U.tolist())
    for x in U:
        rest = [p for p in U if p != x]
        for P1 in itertools.combinations(rest, 4):
            B = frozenset(P1) | {x}; C = (frozenset(rest) - frozenset(P1)) | {x}; pairs.add((B, C))
for U in R10:
    U = frozenset(U.tolist())
    for P1 in itertools.combinations(sorted(U), 5):
        B = frozenset(P1); pairs.add((B, U - B))
for B, C in pairs:
    for A in cand(B, 5, I10) & cand(C, 5, I10): trip.add((A, B, C))
n3 = len(trip) - n1 - n2; print('555 triples', n3, 'from pairs', len(pairs), f'{time.time()-t0:.0f}s', flush=True)
del I10
cands = set()
for tr in trip:
    for perm in itertools.permutations(range(3)):
        S = [perm[r] + 3 * p for r in range(3) for p in tr[r]]   # 5-dim code: coord0 + 3*code4
        if len(S) == 15: cands.add(tuple(sorted(S)))
cands = np.array(sorted(cands), dtype=np.int32); print('candidates', len(cands), f'{time.time()-t0:.0f}s', flush=True)
tab = table(5); keep = np.zeros(len(cands), bool)
for s in range(0, len(cands), 500000): keep[s:s + 500000] = maybe_rule(tab, cands[s:s + 500000])
sup = cands[keep]; print('not rejected mod p', len(sup), f'{time.time()-t0:.0f}s', flush=True)
cs = canon(sup, 5); reps = np.unique(cs, axis=0); print('G5 classes among survivors', len(reps), f'{time.time()-t0:.0f}s', flush=True)
exact = []
for r in reps:
    rA, ins = classify([tuple(int(v) for v in p) for p in decode(r, 5)], 5)
    if ins: exact.append(r)
    assert not (ins and rA < 15)
print(f"n=5 15-rules up to G5: {len(exact)} classes (exact); ({time.time()-t0:.0f}s)")
np.save('L15_reps.npy', np.array(exact))
