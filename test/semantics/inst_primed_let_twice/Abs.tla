---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
P == [](ENABLED (b < 5 /\ a' = 1 /\ LET z == a IN LET w == z IN w' = 1))
Q == [](~ENABLED (b < 5 /\ a' = 0 /\ LET z == a IN LET w == z IN w' = 1))
====
