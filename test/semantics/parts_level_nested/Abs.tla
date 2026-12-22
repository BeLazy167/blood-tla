---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Q == a = 0
W == a = 1
N == a' = 1 - a
L(p) == INSTANCE Low WITH c <- (a + p) % 2
P == L(0)!P
====
