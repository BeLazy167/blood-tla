---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1
Next == /\ x < 3
        /\ x' = x + 1
        /\ LET F == [n \in Nat |-> n + x] IN F'[0] = F[0] + 1
Inv == x # 3
====
