---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S == {n \in {k \in Nat : k < x} : TRUE}
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == ~(1 \in S)
====
