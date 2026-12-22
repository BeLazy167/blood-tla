---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<ToString(<<Nat, 1..3, SUBSET {2}>>)>>)
====
