---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ LET z == a IN LET w == z IN w' = 1))
Q == [](~ENABLED (a' = 0 /\ LET z == a IN LET w == z IN w' = 1))
====
