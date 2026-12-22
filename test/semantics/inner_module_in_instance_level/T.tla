---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
J == INSTANCE Mid
Init == x = 0
Next == UNCHANGED x
Inv == J!Top = 1
====
