---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
N == []<>(ENABLED (b < 5 /\ a' = 1 /\ (<<7, 8>>[a + 1])' = 8))
====
