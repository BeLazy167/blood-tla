---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S == SUBSET {n \in Nat : n < x}
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == ~({1} \in S)
====
