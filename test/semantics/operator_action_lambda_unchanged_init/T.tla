---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Do(O(_, _), a, b) == O(a, b)
Init == Do(LAMBDA a, b : UNCHANGED a, x, 1)
Next == x' = x
Inv == x < 2
====
