---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == Assert(TRUE, 1 \div 0) /\ x' = 1
Inv == TRUE
====
