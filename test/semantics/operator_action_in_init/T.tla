---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Do(O(_, _), a, b) == O(a, b)
Init == Do(\in, x, {1, 2})
Next == x' = x
Inv == x < 2
====
