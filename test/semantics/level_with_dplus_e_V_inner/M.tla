---- MODULE M ----
EXTENDS Integers
CONSTANT c
VARIABLE v
D == c
K(q) == INSTANCE N WITH e <- D + 1, nv <- v
Z == K(1)!S
====
