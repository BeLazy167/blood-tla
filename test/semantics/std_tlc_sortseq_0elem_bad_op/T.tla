---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == SortSeq(<<>>, LAMBDA a, b : 42) = <<>>
====
