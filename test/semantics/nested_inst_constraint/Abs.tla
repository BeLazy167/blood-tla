---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (x + p)
StateOk == L(0)!Cond /\ L(1)!Cond
====
