import numpy as np
from stab import *
from stabenum import all_vectors
from coset import fbasis_matrix
m=4; M=fbasis_matrix(m); V,A=all_vectors(m)
G=(V/np.linalg.norm(V,axis=1,keepdims=True))@M.T
logical=[0b0000,0b0011,0b1100,0b1111]   # pairs (q0,q1),(q2,q3)
other=[x for x in range(16) if x not in logical]
ok=np.flatnonzero(np.linalg.norm(G[:,other],axis=1)<1e-9)
print("stabilizer states inside logical subspace:",len(ok))
L=G[ok][:,logical]
L=L/L[np.arange(len(L)), np.argmax(np.abs(L)>1e-9,axis=1)][:,None]
np.set_printoptions(precision=3,suppress=True,linewidth=160)
# classify: product (rank-1 as 2x2) vs entangled
for v in L:
    mat=v.reshape(2,2)  # index bits: x=0b q3q2q1q0 -> logical bit0 from (q0q1), bit1 from (q2q3): order [00,01(pair A=1),10,11]
    s=np.linalg.svd(mat,compute_uv=False)
    print(np.round(v,3), "entangled" if s[1]>1e-9 else "product")
