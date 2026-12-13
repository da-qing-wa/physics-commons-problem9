from rules import check_rule
from compose import *
st,_,_ = check_rule([(0,0),(1,1),(2,2)])
co = solve_block(4, st); print("m=4 coeffs", coeff_strings(co))
m, a, c = tensor([(4, st, co), (4, st, co)])
print(m, len(a), verify(m, a, c))
