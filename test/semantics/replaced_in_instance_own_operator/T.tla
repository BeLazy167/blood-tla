---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Inc(a) == a + 1
I(Op(_)) == INSTANCE Opm WITH F <- Op
K(k, Op(_)) == INSTANCE Opm WITH F <- Op
R(O(_), G(_), v) == O(G(v)) + 102
Init == x = 0
Next == UNCHANGED x
Inv == I(Inc)!Two(Inc, 1) = 105
====
