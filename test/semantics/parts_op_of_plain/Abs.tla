---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
N == a' = 1 - a
Q(p) == (p = a) /\ [][N]_a
P == Q(0)
====
