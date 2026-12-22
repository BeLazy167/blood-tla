---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
P == [](ENABLED (b < 5 /\ a' = 1 /\ (~(a = 0))'))
Q == [](~ENABLED (b < 5 /\ a' = 0 /\ (~(a = 0))'))
====
