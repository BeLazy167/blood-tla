---- MODULE Abs ----
EXTENDS Integers
CONSTANT K
VARIABLE a
RECURSIVE G(_)
G(n) == IF n = 0 THEN K = 1 ELSE G(n - 1)
Q == G(2)
P == Q /\ [](a \in 0..5)
====
