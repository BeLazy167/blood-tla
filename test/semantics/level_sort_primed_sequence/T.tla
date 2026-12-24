---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
P == SortSeq(<<x'>>, LAMBDA y, z : z' = y)
Init == x = 0
Next == x' = x
====
