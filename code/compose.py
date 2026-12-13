"""Exact tensor-product composition of decompositions, with coefficients in Q(zeta) (basis 1,z,z^2,z^3; z^4=z^2-1).
Block coefficients come from the official checker's exact solver (imported from a copy in ../checker)."""
import sys, os, importlib.util
from fractions import Fraction
from stab import anf_to_json, json_to_anf
from rules import product_anf

_spec = importlib.util.spec_from_file_location("chk", os.path.join(os.path.dirname(__file__), "..", "checker", "check.py"))
chk = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(chk)


def qmul(a, b):
    out = [Fraction(0)] * 7
    for i in range(4):
        for j in range(4):
            out[i + j] += a[i] * b[j]
    for k in (6, 5, 4):                     # z^k = z^{k-2} - z^{k-4}
        out[k - 2] += out[k]; out[k - 4] -= out[k]; out[k] = 0
    return out[:4]


def solve_block(m, anfs):
    """Exact coefficients for a block (m <= 12) via the checker's solver; verified exactly."""
    states = [chk.parse_state(anf_to_json(m, a), m, "s") for a in anfs]
    co = chk.propose_coefficients(m, states)
    assert co is not None, "no coefficients"
    ok, msg = chk.verify_exact(m, states, co)
    assert ok, msg
    return co


def tensor(blocks):
    """blocks: list of (m, anfs, coeffs). Returns (m, anfs, coeffs) for the tensor product."""
    m, anfs, co = blocks[0]
    for (m2, anfs2, co2) in blocks[1:]:
        anfs = [product_anf([(m, a), (m2, b)]) for a in anfs for b in anfs2]
        co = [qmul(x, y) for x in co for y in co2]
        m += m2
    return m, anfs, co


def coeff_strings(co):
    return [[str(x) for x in c] for c in co]


def verify(m, anfs, co):
    states = [chk.parse_state(anf_to_json(m, a), m, "s") for a in anfs]
    return chk.verify_exact(m, states, co)
