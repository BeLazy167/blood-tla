---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
Init == x = [a, b \in Print("F", {1, 2}) |-> a + b]
Next == UNCHANGED x
====
