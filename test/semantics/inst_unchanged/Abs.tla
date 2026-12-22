---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
P == [](ENABLED (UNCHANGED a /\ b' = 5))
====
