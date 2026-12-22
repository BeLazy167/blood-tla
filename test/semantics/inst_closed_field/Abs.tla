---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ [f |-> a].f' = 1))
Q == [](~ENABLED (a' = 0 /\ [f |-> a].f' = 1))
====
