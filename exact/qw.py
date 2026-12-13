"""Exact linear algebra over Q(omega): element (a, b) = a + b*omega with Fractions; omega^2 = -1 - omega."""
from fractions import Fraction as F
import itertools
Z, ONE = (F(0), F(0)), (F(1), F(0))
def mul(x, y): a, b = x; c, d = y; return (a*c - b*d, a*d + b*c - b*d)
def sub(x, y): return (x[0]-y[0], x[1]-y[1])
def inv(x):
    a, b = x; nrm = a*a - a*b + b*b; return ((a - b) / nrm, -b / nrm)
OMP = [ONE, (F(0), F(1)), (F(-1), F(-1))]   # omega^0, omega^1, omega^2
def colvec(x, n):
    return [OMP[sum(k[i] * x[i] for i in range(n)) % 3] for k in itertools.product((0, 1), repeat=n)]
def rank(cols):
    """rank of the matrix with given columns (lists of elements)"""
    M = [list(r) for r in zip(*cols)]; rows, ncol = len(M), len(cols); r = 0
    for c in range(ncol):
        piv = next((i for i in range(r, rows) if M[i][c] != Z), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; iv = inv(M[r][c]); M[r] = [mul(iv, v) for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != Z:
                f = M[i][c]; M[i] = [sub(v, mul(f, w)) for v, w in zip(M[i], M[r])]
        r += 1
    return r
def classify(S, n):
    """exact: returns (rank A_S, e in span)"""
    cols = [colvec(x, n) for x in S]; e = [ONE] + [Z] * (2 ** n - 1)
    rA = rank(cols); return rA, rank(cols + [e]) == rA

def full_rule(S, n):
    """exact: does S carry a rule with ALL weights nonzero?  Solve A c = e (RREF); coordinate i is forced to 0 iff it is
    0 in the particular solution and in every null-space vector.  Otherwise a generic solution is nonzero everywhere."""
    cols = [colvec(x, n) for x in S]; k = len(cols); rows = 2 ** n
    M = [[cols[j][i] for j in range(k)] + [ONE if i == 0 else Z] for i in range(rows)]
    r = 0; pivc = []
    for c in range(k + 1):
        piv = next((i for i in range(r, rows) if M[i][c] != Z), None)
        if piv is None: continue
        if c == k: return False                       # inconsistent: e not in span
        M[r], M[piv] = M[piv], M[r]; iv = inv(M[r][c]); M[r] = [mul(iv, v) for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != Z:
                f = M[i][c]; M[i] = [sub(v, mul(f, w)) for v, w in zip(M[i], M[r])]
        pivc.append(c); r += 1
    free = [c for c in range(k) if c not in pivc]
    for i, c in enumerate(pivc):   # pivot variable c = M[i][k] - sum_f M[i][f] x_f
        if M[i][k] == Z and all(M[i][f] == Z for f in free): return False
    return True
