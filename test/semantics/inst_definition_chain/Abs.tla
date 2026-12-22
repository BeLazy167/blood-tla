---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
Bar == Foo + 1
N == Bar' = 3 /\ a' = 2
P == [](ENABLED N)
====
