---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
RECURSIVE F(_)
RECURSIVE G(_)
F(n) == IF n = 0 THEN a ELSE G(n - 1)
G(n) == IF n = 0 THEN 7 ELSE F(n - 1)
Bar == F(2)
Foo == G(1)
P == [](ENABLED (a' = 1 /\ Bar' = 1)) /\ [](ENABLED (a' = 1 /\ Foo' = 1))
====
