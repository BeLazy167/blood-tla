---- MODULE T ----
VARIABLE x
D(Op(_)) == Op(1)
I == INSTANCE M WITH F <- D
Init == x = 0
Next == x' = x
====
