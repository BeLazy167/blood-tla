---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (x + p)
Rec == [c0 |-> L(0)!Val, c1 |-> L(1)!Val, c1p |-> L(1)!Val']
====
