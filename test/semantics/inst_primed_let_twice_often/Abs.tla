---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
N == []<>(ENABLED (b < 5 /\ a' = 1 /\ LET z == a IN LET w == z IN w' = 1))
====
