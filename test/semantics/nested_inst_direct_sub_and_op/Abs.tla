---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (x + p), Op <- LAMBDA a : p + a
Val == L(1)!Val + L(2)!Check
====
