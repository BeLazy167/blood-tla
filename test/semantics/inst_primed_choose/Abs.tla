---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
P == [](ENABLED (b < 5 /\ a' = 1 /\ (CHOOSE q \in {a} : TRUE)' = 1))
Q == [](~ENABLED (b < 5 /\ a' = 0 /\ (CHOOSE q \in {a} : TRUE)' = 1))
====
