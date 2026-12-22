---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
---- MODULE Inner ----
CONSTANT k
Q == k
====
---- MODULE Deep ----
J == INSTANCE Inner WITH k <- 3
====
Init == x = 0
Next == UNCHANGED x
Inv == LET I == INSTANCE Inner WITH k <- 2 IN I!Q = 2
====
