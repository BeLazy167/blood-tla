---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ \E i \in {1} : LET z == a + i IN z' = 2))
Q == [](~ENABLED (a' = 0 /\ \E i \in {1} : LET z == a + i IN z' = 2))
====
