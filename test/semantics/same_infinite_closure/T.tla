---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = ([n \in Nat |-> n] = [n \in Nat |-> n + 1])
Next == UNCHANGED x
====
