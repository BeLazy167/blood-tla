---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Thing == \A n \in ([](x = 0)) : TRUE
Inv == TRUE
====
