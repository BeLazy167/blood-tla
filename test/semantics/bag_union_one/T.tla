---- MODULE T ----
EXTENDS Integers, Bags, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == BagUnion({5}) = 5
====
