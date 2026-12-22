---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Can(p) == ENABLED (p' = 1 /\ a' = 2)
P == [](Can(a))
====
