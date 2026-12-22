---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1
Next == /\ x < 3
        /\ x' = x + 1
        /\ \E f \in {[n \in Nat |-> n + x]} : (f[0])' = x
Inv == x # 3
====
