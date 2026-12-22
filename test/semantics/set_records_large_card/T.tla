---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == Cardinality([a : 1..30000, b : 1..30000]) = 900000000
====
