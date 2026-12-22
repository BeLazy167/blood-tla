---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
N == Foo' = 2
P == [](ENABLED (N /\ a' = 2))
====
