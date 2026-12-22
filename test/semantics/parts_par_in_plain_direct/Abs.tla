---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
L(p) == INSTANCE Low WITH c <- (a + p) % 2
====
