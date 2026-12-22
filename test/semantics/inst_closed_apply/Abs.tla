---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ (<<7, 8>>[a + 1])' = 8))
Q == [](~ENABLED (a' = 0 /\ (<<7, 8>>[a + 1])' = 8))
====
