---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
ASSUME PrintT(<<{1 \in y : y \in {{1}, {2}}}>>)
====
