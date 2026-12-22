---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Do(p) == [TRUE]_(p)
Thing == Do([](x = 0))
Inv == TRUE
====
