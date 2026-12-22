---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
C == CHOOSE f \in {[n \in Nat |-> x]} : TRUE
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == C[0] = 1
====
