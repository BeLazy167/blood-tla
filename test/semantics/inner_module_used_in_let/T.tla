---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
CONSTANT k
Q == k
====

Init == x = 0
Next == UNCHANGED x
Inv == LET I == INSTANCE Inner WITH k <- 2 IN I!Q = 2
====
