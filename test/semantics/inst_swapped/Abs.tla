---- MODULE Abs ----
EXTENDS Integers
VARIABLES x, y
N == x' = 1 - x /\ y' = y
P == [](ENABLED (x' = y /\ y' = x)) /\ WF_<<x, y>>(N)
====
