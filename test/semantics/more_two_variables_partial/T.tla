---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == \E f \in {[n \in Nat |-> x' + y]} : x' = 1 /\ y' = f[0]
Inv == y = 0
====
