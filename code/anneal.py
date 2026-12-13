"""BSS-style simulated annealing over sets of stabilizer states (dense vectors) to put F^m in their span.
Moves: apply a random Clifford gate (H, S, CZ, CNOT, or X/Z) to one state. Optional C-orbit mode: each free state s
contributes s, C s, C^2 s (C = order-3 Clifford on all qubits).
Usage: anneal.py m r_free orbit(0/1) steps seed restarts [extra_free_states]
(with orbit=1: r_free states are expanded to C-orbits, extra_free states are used as they are)"""
import numpy as np, sys, time, json
from stab import *
m, k, orbit, steps, seed, restarts = map(int, sys.argv[1:7])
extra = int(sys.argv[7]) if len(sys.argv) > 7 else 0
rng = np.random.default_rng(seed)
C, _ = find_C()
target = face(m); target = target / np.linalg.norm(target)
N = 1 << m
idx = np.arange(N)
bit = lambda q: (idx >> q) & 1

def gate(v):
    g = rng.integers(5); a = rng.integers(m)
    if g == 0: return apply_1q(v, H, a, m)
    if g == 1: return apply_1q(v, S, a, m)
    b = (a + 1 + rng.integers(m - 1)) % m
    if g == 2: return v * np.where(bit(a) & bit(b), -1, 1)
    if g == 3: return v[idx ^ (bit(a) << b)]                    # CNOT a->b
    return apply_1q(v, X if rng.random() < .5 else Z, a, m)

def expand(states):
    if not orbit: return states
    out = list(states[k:])
    for s in states[:k]:
        s1 = apply_all(s, C, m); s2 = apply_all(s1, C, m); out += [s, s1, s2]
    return out

def cost(states):
    Q, _ = np.linalg.qr(np.array(expand(states)).T)
    return 1 - np.linalg.norm(Q.conj().T @ target) ** 2

best_all = 1
for rs in range(restarts):
    st = []
    for _ in range(k + extra):
        v = np.zeros(N, complex); v[rng.integers(N)] = 1
        for _ in range(4 * m * m): v = gate(v)
        st.append(v)
    c = cost(st); beta0, beta1 = 20, 4000
    for t in range(steps):
        beta = beta0 * (beta1 / beta0) ** (t / steps)
        j = rng.integers(k + extra); old = st[j]
        st[j] = gate(old)
        c2 = cost(st)
        if c2 <= c or rng.random() < np.exp(-beta * (c2 - c)): c = c2
        else: st[j] = old
        if c < 1e-12: break
    best_all = min(best_all, c)
    print(f"restart {rs}: final cost {c:.3e} (best {best_all:.3e})", flush=True)
    if c < 1e-12:
        vecs = expand(st)
        ok, r, _ = check_vectors(m, vecs)
        anfs = [vec_to_anf(v) for v in vecs]
        print("FOUND", ok, r, json.dumps({"m": m, "states": [anf_to_json(m, a) for a in anfs]}), flush=True)
        break
