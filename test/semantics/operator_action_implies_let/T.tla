---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 3 /\ LET Do(O(_, _), a, b) == O(a, b) IN Do(=>, TRUE, x' = 1)
Inv == x < 2
====
