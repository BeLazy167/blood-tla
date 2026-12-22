---- MODULE Abs ----
EXTENDS Integers
CONSTANT F(_)
VARIABLE a
P == [](ENABLED (a' = F(a) /\ F(a') = 9))
====
