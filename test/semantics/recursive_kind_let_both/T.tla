---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Z == LET RECURSIVE Fo(_, _)
         Fo(O(_), Q(_)) == IF 0 = 0 THEN 0 ELSE O(0) + Fo(O, Q) IN 1
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
