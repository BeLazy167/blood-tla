---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Ap(f, n) == f[n]
Init == x = 1
Next == /\ x < 3
        /\ x' = x + 1
        /\ Ap([n \in Nat |-> n + x]', 0) = x + 1
Inv == x # 3
====
