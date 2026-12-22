---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == \E i \in {0, 1} : IF i = 0 THEN FALSE ELSE "a"
====
