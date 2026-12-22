---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ (\A i \in {1} : a = i)'))
Q == [](~ENABLED (a' = 0 /\ (\A i \in {1} : a = i)'))
====
