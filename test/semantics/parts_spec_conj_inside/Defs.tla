---- MODULE Defs ----
EXTENDS Integers
VARIABLE a
N == a' = 1 - a
R(p) == (a = p) /\ [](a \in 0..1)
P == R(0) /\ [][N]_a
====
