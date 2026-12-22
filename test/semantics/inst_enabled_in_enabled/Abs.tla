---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
P == [](ENABLED (a' = 2 /\ ENABLED (a' = 5)))
====
