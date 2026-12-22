---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Thing == SelectSeq(<<1>>, LAMBDA n : [](x = 0))
Inv == TRUE
====
