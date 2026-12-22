---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ {a}' = {1}))
Q == [](~ENABLED (a' = 0 /\ {a}' = {1}))
====
