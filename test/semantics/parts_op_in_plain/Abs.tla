---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
L == INSTANCE Low WITH c <- (a + 0) % 2
Q(p) == (p = 0) /\ L!Spec
P == Q(0)
====
