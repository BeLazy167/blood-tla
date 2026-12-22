---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
Init == x = {a + b : a, b \in Print("M", {1, 2})}
Next == UNCHANGED x
====
