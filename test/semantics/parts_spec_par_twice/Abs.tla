---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
L(p) == INSTANCE Low WITH c <- a
S == L(0)!S
====
