"""Core utilities: face state, affine-normal-form (ANF) stabilizer states, conversions, float verifier.

Index convention: basis index x has bit j = qubit j (matches the checker: character j of a bit string is qubit j).
"""
import itertools
import json
import numpy as np

S3 = np.sqrt(3.0)
W = (1 + 1j) / (1 + S3)          # |F> ~ |0> + W|1>
ZETA = np.exp(1j * np.pi / 6)


def popcount_array(m):
    x = np.arange(1 << m)
    c = np.zeros(1 << m, dtype=np.int64)
    for j in range(m):
        c += (x >> j) & 1
    return c


def face(m):
    """Unnormalised |F>^{(x)m}, amplitude W^{|x|}."""
    return W ** popcount_array(m)


# ------------------------------------------------------------------ ANF
def anf_to_vec(m, shift, basis, d=None, Q=()):
    """shift: int, basis: list of ints, d: list of ints mod 4, Q: iterable of (a,b) pairs."""
    k = len(basis)
    d = [0] * k if d is None else d
    v = np.zeros(1 << m, dtype=complex)
    for u in range(1 << k):
        x = shift
        ph = 0
        for a in range(k):
            if (u >> a) & 1:
                x ^= basis[a]
                ph += d[a]
        for (a, b) in Q:
            if (u >> a) & 1 and (u >> b) & 1:
                ph += 2
        v[x] += 1j ** (ph % 4)
    return v


def vec_to_anf(v, tol=1e-9):
    """Convert a vector proportional to a stabilizer state into ANF (shift, basis, d, Q). Raises if not stabilizer."""
    v = np.asarray(v, dtype=complex)
    nz = np.flatnonzero(np.abs(v) > tol * np.max(np.abs(v)))
    shift = int(nz[0])
    # basis of the linear space spanned by (support XOR shift), reduced echelon -> pick pivots
    piv = {}
    basis = []
    for x in nz:
        y = int(x) ^ shift
        z = y
        while z:
            h = z.bit_length() - 1
            if h in piv:
                z ^= piv[h]
            else:
                piv[h] = z
                basis.append(y)
                break
    k = len(basis)
    if len(nz) != (1 << k):
        raise ValueError("support is not an affine subspace")
    a0 = v[shift]
    amp = lambda x: v[x] / a0
    def ph(z):
        q = np.angle(z) / (np.pi / 2)
        r = int(round(q)) % 4
        if abs(abs(z) - 1) > 1e-6 or abs(q - round(q)) > 1e-6:
            raise ValueError("amplitude is not a power of i")
        return r
    d = [ph(amp(shift ^ g)) for g in basis]
    Q = []
    for a in range(k):
        for b in range(a + 1, k):
            p = ph(amp(shift ^ basis[a] ^ basis[b]))
            t = (p - d[a] - d[b]) % 4
            if t == 2:
                Q.append((a, b))
            elif t != 0:
                raise ValueError("not a stabilizer state (bad quadratic phase)")
    m = (len(v) - 1).bit_length()
    w = anf_to_vec(m, shift, basis, d, Q)
    if not np.allclose(w * a0, v, atol=1e-7 * np.max(np.abs(v))):
        raise ValueError("not a stabilizer state (verification failed)")
    return shift, basis, d, Q


def bits(x, m):
    return "".join(str((x >> j) & 1) for j in range(m))


def anf_to_json(m, anf):
    shift, basis, d, Q = anf
    out = {"shift": bits(shift, m), "basis": [bits(g, m) for g in basis]}
    if any(d):
        out["d"] = [int(t) for t in d]
    if Q:
        out["Q"] = [[int(a), int(b)] for a, b in Q]
    return out


def json_to_anf(m, obj):
    p = lambda s: int(s[::-1], 2)
    basis = [p(b) for b in obj["basis"]]
    return p(obj["shift"]), basis, obj.get("d", [0] * len(basis)), [tuple(e) for e in obj.get("Q", [])]


# ------------------------------------------------------------------ verification
def residual(target, states):
    """Relative residual of least squares target ~ sum c_j states_j."""
    A = np.array(states).T
    c, *_ = np.linalg.lstsq(A, target, rcond=None)
    return np.linalg.norm(A @ c - target) / np.linalg.norm(target), c


def check_vectors(m, vecs, tol=1e-9):
    r, c = residual(face(m), vecs)
    return r < tol, r, c


# ------------------------------------------------------------------ single-qubit Cliffords
I2 = np.eye(2, dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
S = np.diag([1, 1j])
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1]).astype(complex)


def find_C():
    """Order-3 Clifford with C X C^+ = Y, C Y C^+ = Z, C Z C^+ = X."""
    gens = {"H": H, "S": S}
    for L in range(1, 6):
        for word in itertools.product("HS", repeat=L):
            U = I2
            for g in word:
                U = gens[g] @ U
            ok = all(np.allclose(U @ P @ U.conj().T, Q) for P, Q in [(X, Y), (Y, Z), (Z, X)])
            if ok:
                return U, "".join(word)
    raise RuntimeError


def apply_1q(v, U, q, m):
    t = v.reshape([2] * m)  # axis order: reshape gives most significant bit first -> axis m-1-q is qubit q
    ax = m - 1 - q
    t = np.moveaxis(np.tensordot(U, t, axes=([1], [ax])), 0, ax)
    return t.reshape(-1)


def apply_all(v, U, m):
    for q in range(m):
        v = apply_1q(v, U, q, m)
    return v


def write_submission(path, entries):
    """entries: list of dicts {m, states (list of ANF tuples), coefficients (optional list of 4-string lists)}."""
    out = []
    for e in entries:
        d = {"m": e["m"], "states": [anf_to_json(e["m"], a) for a in e["states"]]}
        if e.get("coefficients") is not None:
            d["coefficients"] = e["coefficients"]
        out.append(d)
    with open(path, "w") as f:
        json.dump({"decompositions": out}, f)
