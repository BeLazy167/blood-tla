---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
CONSTANT K
VARIABLE x
St == x
Init == x = 0
Next == UNCHANGED x
Inv == K = 0
====
