---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
P == [](ENABLED (a' = 1 - a /\ b' = a /\ UNCHANGED (a + b)))
====
