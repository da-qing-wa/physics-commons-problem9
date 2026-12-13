"""Exhaustive search for cubature rules of size k on mu_3^n containing the origin (translation symmetry).
Batched QR test, parallel over the second point. Usage: cub_exh.py n k workers"""
import numpy as np, itertools, sys, os
from multiprocessing import Pool
from cubature import moment_matrix

n, k, W = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
pts, A = moment_matrix(n)
N = len(pts)

def work(first):
    hits = []
    rest = range(first + 1, N)
    it = itertools.combinations(rest, k - 2)
    while True:
        chunk = list(itertools.islice(it, 100000))
        if not chunk: break
        idx = np.empty((len(chunk), k), dtype=np.int64)
        idx[:, 0] = 0; idx[:, 1] = first; idx[:, 2:] = np.array(chunk).reshape(len(chunk), k - 2)
        B = A[:, idx].transpose(1, 0, 2)                    # (b, 2^n, k)
        Q, R = np.linalg.qr(B)
        res = 1 - np.sum(np.abs(Q[:, 0, :]) ** 2, axis=1)
        for j in np.flatnonzero(res < 1e-8):
            cols = idx[j]
            c, *_ = np.linalg.lstsq(A[:, cols], np.eye(len(A))[0], rcond=None)
            if np.linalg.norm(A[:, cols] @ c - np.eye(len(A))[0]) < 1e-9:
                hits.append(tuple(int(x) for x in cols))
    return first, hits

if __name__ == "__main__":
    os.environ["OMP_NUM_THREADS"] = "1"
    allhits = []
    with Pool(W) as p:
        for first, hits in p.imap_unordered(work, range(1, N - k + 2)):
            allhits += hits
            if hits: print("first", first, "hits", len(hits), [tuple(map(tuple, pts[list(h)])) for h in hits[:2]], flush=True)
    print("n", n, "k", k, "total rules containing origin:", len(allhits), flush=True)
    np.save(f"../runs/cub_n{n}_k{k}.npy", np.array(allhits, dtype=np.int64).reshape(-1, k))
