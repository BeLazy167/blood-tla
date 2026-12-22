---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
Q == 1
====
I == INSTANCE Inner
R == 5
Init == x = 0
Next == UNCHANGED x
Inv == I!Q = 5
====
