---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
P == [](LET t == a IN ENABLED (t' = 1 /\ a' = 2))
====
