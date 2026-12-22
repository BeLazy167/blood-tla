---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Inc(a) == a + 1
I(Op(_)) == INSTANCE Opm WITH F <- Op
K(k, Op(_)) == INSTANCE Opm WITH F <- Op
R3(A(_), O(_), v) == A(O(v)) + 2
E(X(_)) == INSTANCE Deepm
Init == x = 0
Next == UNCHANGED x
Inv == E(Inc)!I(Inc)!Use(2) = 6
====
