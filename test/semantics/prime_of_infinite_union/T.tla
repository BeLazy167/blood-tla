---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S == {n \in Nat : n = x} \cup {0}
Init == x = 1
Next == /\ x < 3
        /\ x' = x + 1
        /\ (x + 1) \in S'
Inv == x # 3
====
