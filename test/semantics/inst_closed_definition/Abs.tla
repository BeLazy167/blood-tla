---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ Foo' = 1))
Q == [](~ENABLED (a' = 0 /\ Foo' = 1))
====
