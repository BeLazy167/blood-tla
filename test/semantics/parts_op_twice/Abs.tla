---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
N == a' = 1 - a
R(p) == (p = a) /\ [][N]_a
Q(p) == R(p)
====
