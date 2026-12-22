---- MODULE Abs ----
EXTENDS Integers
CONSTANT C
VARIABLE a
P == [](ENABLED (a' = C + 1 /\ C' = C))
====
