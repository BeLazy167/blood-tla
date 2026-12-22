---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
P == [](ENABLED (a' \in {5, 6} /\ a' = 7))
====
