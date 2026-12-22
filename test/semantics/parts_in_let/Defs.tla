---- MODULE Defs ----
EXTENDS Integers
VARIABLE a
P == LET R(p) == [](a = p) IN R(0)
====
