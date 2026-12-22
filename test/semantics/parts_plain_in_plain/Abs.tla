---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
L == INSTANCE Low WITH c <- (a + 0) % 2
P == L!Spec
====
