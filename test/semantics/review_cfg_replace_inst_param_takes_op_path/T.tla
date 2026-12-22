---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
I(Op(_)) == INSTANCE MHO2 WITH F <- Op
R(Op(_), v) == Op(v) + 10
Inc(a) == a + 1
Init == x = I(Inc)!Use(2)
Next == UNCHANGED x
====
