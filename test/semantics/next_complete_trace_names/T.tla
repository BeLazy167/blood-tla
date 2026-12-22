---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
A(i) == x < 3 /\ x' = x + 1 /\ (i = 2 \/ i < 3)
Init == x = 0
Next == A(1) \/ A(2)
Inv == x < 2
====
