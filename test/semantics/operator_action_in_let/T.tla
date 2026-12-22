---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 3 /\ LET Do(O(_, _), a, b) == O(a, b) IN Do(\in, x', {1, 2})
Inv == x < 2
====
