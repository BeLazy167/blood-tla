---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
Init == x = 0 /\ \E a, b \in Print("S", {1, 2}) : a = b
Next == UNCHANGED x
====
