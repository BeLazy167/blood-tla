---- MODULE M ----
EXTENDS Integers
VARIABLES c, v
D == c
K(q) == INSTANCE N WITH e <- (LET g(a) == a + c IN g(1)), nv <- v
====
