---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Q == a = 0
W == a = 1
N == a' = 1 - a
L == INSTANCE Low WITH c <- a
P == TRUE => L!R
====
