---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
P == [](ENABLED <<a' = 0 /\ b' = b>>_<<a, b>>)
====
