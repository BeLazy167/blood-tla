---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
P == [](ENABLED ((ENABLED (a' = 1))' /\ a' = 2))
====
