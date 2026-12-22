---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == \A i \in {1} : LET n == 5 I == INSTANCE Part WITH v <- x, c <- i + n IN I!R = {7} /\ I!S(2) = 6
====
