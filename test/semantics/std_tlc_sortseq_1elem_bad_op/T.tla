---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == SortSeq(<<1>>, LAMBDA a, b : 42) = <<1>>
====
