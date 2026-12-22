---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
P == [](ENABLED (b < 5 /\ a' = 1 /\ \E i \in {1} : LET z == a + i IN z' = 2))
Q == [](~ENABLED (b < 5 /\ a' = 0 /\ \E i \in {1} : LET z == a + i IN z' = 2))
====
