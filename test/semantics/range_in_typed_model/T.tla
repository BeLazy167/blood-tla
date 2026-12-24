---- MODULE T ----
EXTENDS Integers
CONSTANT A_1
VARIABLE x
Init == x = 0
Next == x = 0 /\ x' = 1
Inv == ~(A_1 \in 1..3) /\ ~(1 \in 2..1) /\ (2 \in 1..3)
====
