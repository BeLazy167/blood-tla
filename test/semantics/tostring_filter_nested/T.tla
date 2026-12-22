---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<ToString(SUBSET {s \in SUBSET {1, 2} : s # {}}), ToString([{s \in SUBSET {1} : TRUE} -> 1..2])>>)
====
