---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Thing == [<<1>> EXCEPT ![1] = [](x = 0)]
Inv == TRUE
====
