---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
Q == P + 1
====
INSTANCE Inner
R == 5
Init == x = 0
Next == UNCHANGED x
Inv == Q = 8
====
