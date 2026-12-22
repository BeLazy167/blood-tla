---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Will(act) == WF_a(act)
P == Will(a' = 1 - a)
====
