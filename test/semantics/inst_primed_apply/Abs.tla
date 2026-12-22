---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
P == [](ENABLED (b < 5 /\ a' = 1 /\ (<<7, 8>>[a + 1])' = 8))
Q == [](~ENABLED (b < 5 /\ a' = 0 /\ (<<7, 8>>[a + 1])' = 8))
====
