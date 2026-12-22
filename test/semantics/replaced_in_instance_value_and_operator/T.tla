---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Inc(a) == a + 1
I(Op(_)) == INSTANCE Opm WITH F <- Op
K(k, Op(_)) == INSTANCE Opm WITH F <- Op
R(k, O(_), v) == k + O(v)
Init == x = 0
Next == UNCHANGED x
Inv == K(5, Inc)!Use(2) = 8
====
