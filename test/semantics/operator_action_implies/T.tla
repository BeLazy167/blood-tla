---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Do(O(_, _), a, b) == O(a, b)
Init == x = 0
Next == x < 3 /\ Do(=>, TRUE, x' = 1)
Inv == x < 2
====
