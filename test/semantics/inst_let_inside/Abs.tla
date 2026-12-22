---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
P == [](ENABLED (LET t == a IN t' = 1 /\ a' = 1))
====
