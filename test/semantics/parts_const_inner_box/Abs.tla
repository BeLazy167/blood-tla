---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Init == a = 1
Next == a' = 1 - a
J == a = 1
P == []J
====
