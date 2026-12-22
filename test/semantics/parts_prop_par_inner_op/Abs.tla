---- MODULE Abs ----
EXTENDS Integers
CONSTANT K
VARIABLE a
Init == a = 0
Next == a' = 1 - a
J(z) == [](a = z)
P == J(K)
====
