---- MODULE T ----
VARIABLE x
Ap(G(_), a) == G(a)
H(p) == Ap(LAMBDA z : p', 1)
I == INSTANCE M WITH F <- H
Init == x = 0
Next == x' = x
====
