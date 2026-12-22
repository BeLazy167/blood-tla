---- MODULE Abs ----
EXTENDS Integers
CONSTANT K
VARIABLE a
Q == K = 1
P == LET z == K = 1 IN z /\ [](a \in 0..5)
====
