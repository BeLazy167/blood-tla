---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Ap(O(_)) == O(2) = x + 3
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == LET I(b) == INSTANCE Part WITH v <- x, c <- b IN Ap(I(1)!Q)
====
