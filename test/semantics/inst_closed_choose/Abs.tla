---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ (CHOOSE q \in {a} : TRUE)' = 1))
Q == [](~ENABLED (a' = 0 /\ (CHOOSE q \in {a} : TRUE)' = 1))
====
