import numpy as np
from stab import *
from stabenum import all_vectors
C,_=find_C()
def batch_resid(T, Vs):  # Vs: (N, r, D)
    A = np.transpose(Vs,(0,2,1))
    Qm,_ = np.linalg.qr(A)
    proj = np.einsum('nij,nj->ni', Qm, np.einsum('nji,j->ni', Qm.conj(), T))
    return np.linalg.norm(proj - T[None], axis=1)/np.linalg.norm(T)
import sys
for m in map(int, sys.argv[1:]):
    V,A = all_vectors(m)
    Cm = np.array([[1]],complex)
    for _ in range(m): Cm=np.kron(Cm,C)
    V1 = V @ Cm.T; V2 = V1 @ Cm.T
    T=face(m)
    res = batch_resid(T, np.stack([V,V1,V2],1))
    idx=np.flatnonzero(res<1e-9)
    print(m, len(V), "C-orbit hits:", len(idx), "min res", res.min())
    for i in idx[:4]: print("   ", A[i])
