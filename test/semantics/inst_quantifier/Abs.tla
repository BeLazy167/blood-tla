---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
N(i) == a' = i
P == [](\A i \in 0..3 : ENABLED (N(i) /\ a' \in 0..3))
====
