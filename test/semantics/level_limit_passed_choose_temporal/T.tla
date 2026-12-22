---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Do(p) == CHOOSE n \in {1} : p
Run(O(_), q) == O(q)
Thing == Run(Do, [](x = 0))
Inv == TRUE
====
