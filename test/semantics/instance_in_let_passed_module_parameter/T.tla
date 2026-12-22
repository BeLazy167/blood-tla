---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Ap(O(_)) == O(2) = x + 3
I(b) == INSTANCE Part WITH v <- x, c <- b
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == Ap(I(1)!Q)
====
