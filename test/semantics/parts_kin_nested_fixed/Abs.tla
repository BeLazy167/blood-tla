---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
M == INSTANCE Low WITH L <- 0
R == M!Q
P == R /\ [](a \in 0..5)
====
