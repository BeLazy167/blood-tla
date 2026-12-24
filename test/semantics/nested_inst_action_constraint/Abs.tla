---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
L(p) == INSTANCE Low WITH c <- (IF x = p THEN 1 ELSE x % 2)
ActOk == L(0)!Ok /\ (L(1)!Val' \in {0, 1})
====
