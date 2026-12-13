import numpy as np
from collections import Counter
from stab import *
from stabenum import all_vectors
from coset import fbasis_matrix
np.set_printoptions(precision=4, suppress=True, linewidth=150)
for m in [1,2,3]:
    M=fbasis_matrix(m); V,A=all_vectors(m); pc=popcount_array(m)
    G=(V/np.linalg.norm(V,axis=1,keepdims=True))@M.T
    zero = np.abs(G)<1e-9
    cnt=Counter()
    for i in range(len(V)):
        sup=tuple(sorted(set(pc[~zero[i]])))
        cnt[(sup, int((~zero[i]).sum()))]+=1
    print("m",m)
    for k,v in sorted(cnt.items()): print("   weights",k[0],"#support",k[1],":",v)
M=fbasis_matrix(2); b=np.array([1,0,0,1j]); print("b in F-basis", M@b/np.linalg.norm(b))
