---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
VARIABLE y
ASSUME y = 0
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
