---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
P == [](ENABLED (b < 5 /\ a' = 1 /\ (\A i \in {1} : a = i)'))
Q == [](~ENABLED (b < 5 /\ a' = 0 /\ (\A i \in {1} : a = i)'))
====
