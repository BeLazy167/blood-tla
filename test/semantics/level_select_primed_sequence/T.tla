---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
P == SelectSeq(<<x'>>, LAMBDA z : z' = 1)
Init == x = 0
Next == x' = x
====
