---- MODULE M ----
EXTENDS Integers
CONSTANT c
VARIABLE v
D == c
K(q) == INSTANCE N WITH e <- (LET g(a) == a + c IN g(1)), nv <- v
Z == K(1)!S
====
