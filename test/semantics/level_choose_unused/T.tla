---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == (CHOOSE i \in {1, 2} : LET y == x IN TRUE) = 2
====
