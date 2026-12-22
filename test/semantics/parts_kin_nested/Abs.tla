---- MODULE Abs ----
EXTENDS Integers
CONSTANT K
VARIABLE a
M == INSTANCE Low WITH L <- K
P == M!P /\ [](a \in 0..5)
====
