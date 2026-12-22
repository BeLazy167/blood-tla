---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Q == a = 0
W == a = 1
N == a' = 1 - a
F(p) == []<>(p = 0)
P == F(a)
====
