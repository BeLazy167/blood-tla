---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
f[a \in DOMAIN f] == a
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
