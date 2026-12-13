"""Turn a cubature rule T (points in Z_3^n) into stabilizer states on m = 2n qubits: (x)_p (C^{k_p} (x) I)(|00>+i|11>)."""
import numpy as np
from stab import *

C, _ = find_C()
_b0 = np.array([1, 0, 0, 1j])
PAIR = []
for k in range(3):
    v = _b0.copy()
    for _ in range(k):
        v = apply_1q(v, C, 0, 2)
    PAIR.append(vec_to_anf(v))          # ANF on 2 qubits


def product_anf(parts):
    """parts: list of (mq, anf); qubits concatenated in order."""
    shift, basis, d, Q, off = 0, [], [], [], 0
    for mq, (s, b, dd, qq) in parts:
        kb = len(basis)
        shift |= s << off
        basis += [g << off for g in b]
        d += list(dd)
        Q += [(a + kb, c + kb) for a, c in qq]
        off += mq
    return shift, basis, d, Q


def rule_states(T, sign=1):
    return [product_anf([(2, PAIR[(sign * int(k)) % 3]) for k in t]) for t in T]


def check_rule(T):
    n = len(T[0]); m = 2 * n
    for sign in (1, -1):
        st = rule_states(T, sign)
        ok, r, c = check_vectors(m, [anf_to_vec(m, *a) for a in st])
        if ok:
            return st, sign, r
    return None, None, r
