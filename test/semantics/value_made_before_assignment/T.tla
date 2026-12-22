---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1
Next == /\ x < 3
        /\ \E f \in {[n \in Nat |-> x']} : x' = x + 1 /\ f[0] = x + 1
Inv == x # 3
====
