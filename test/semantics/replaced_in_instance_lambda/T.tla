---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Inc(a) == a + 1
I(Op(_)) == INSTANCE Opm WITH F <- Op
K(k, Op(_)) == INSTANCE Opm WITH F <- Op
R(O(_), v) == O(v) + 10
Init == x = 0
Next == UNCHANGED x
Inv == I(LAMBDA a : a + x)!Use(2) = 12
====
