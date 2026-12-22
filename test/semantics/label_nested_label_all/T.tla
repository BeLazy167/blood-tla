---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == \E n \in {0} : L(n) :: \A m \in {0} : M(n, m) :: x = n
====
