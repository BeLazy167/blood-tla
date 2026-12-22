---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT K
VARIABLE x
Init == x = K
Next == x' = x
====
