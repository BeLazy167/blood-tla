---- MODULE T ----
VARIABLE x
D(Op(_)) == Op(1)
F(G(_)) == G(2)
Bad == F(D)
Init == x = 0
Next == x' = x
====
