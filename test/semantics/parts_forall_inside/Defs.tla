---- MODULE Defs ----
EXTENDS Integers
VARIABLE a
R(p) == [](a = p)
P == \A i \in {0} : R(i)
====
