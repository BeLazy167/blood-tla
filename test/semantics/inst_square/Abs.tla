---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
P == [](ENABLED ([a' = 9 /\ FALSE]_<<a, b>> /\ a' = a /\ b' = 3))
====
