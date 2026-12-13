"""Symmetric-pair alphabet split into C(x)C orbits; MILP for small n with GHZ_F orbit + one extra orbit."""
import numpy as np, itertools, sys, time
from sites import sympair_alphabet, build, milp_rank, states_for
from stab import find_C, apply_1q, anf_to_vec, check_vectors
from coset import fbasis_matrix
Y = sympair_alphabet()
C, _ = find_C(); M2 = fbasis_matrix(2)
def norm(f): return f / f[0]
vecs = [norm(y[2]) for y in Y]
def act(i):
    v = anf_to_vec(2, *Y[i][1]); v = apply_1q(apply_1q(v, C, 0, 2), C, 1, 2)
    f = M2 @ v; f = norm(np.array([f[0], np.sqrt(2) * f[1], f[3]]))
    return [j for j in range(len(Y)) if np.allclose(vecs[j], f)][0]
seen, orbs = set(), []
for i in range(len(Y)):
    if i in seen: continue
    o = [i]; j = act(i)
    while j != i: o.append(j); j = act(j)
    seen |= set(o); orbs.append(o)
ghz = [o for o in orbs if all(abs(vecs[i][1]) < 1e-9 for i in o)][0]
print("orbits:", orbs, "GHZ orbit:", ghz)
n = int(sys.argv[1]); tl = float(sys.argv[2])
for o in orbs:
    if o == ghz: continue
    al = [Y[i] for i in ghz + o]
    al = [(a[0], a[1], norm(a[2])) for a in al]
    pts, A = build([al] * n)
    t = time.time(); out, res = milp_rank(A, time_limit=tl)
    if out is None: print("extra orbit", o, "none"); continue
    T, err, c = out
    m = 2 * n; st = states_for([al] * n, pts, T)
    ok, r, _ = check_vectors(m, [anf_to_vec(m, *a) for a in st])
    print(f"n={n} extra orbit {o}: rank {len(T)} bound {res.mip_dual_bound:.1f} status {res.status} check {ok} t={time.time()-t:.0f}s", flush=True)
