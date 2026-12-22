---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
w == <<a, b>>
P == [](ENABLED (UNCHANGED w /\ a' = a /\ b' = 7))
====
