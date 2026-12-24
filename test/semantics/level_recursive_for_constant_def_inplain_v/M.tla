---- MODULE M ----
EXTENDS Integers
VARIABLE v
RECURSIVE Q(_)
Q(i) == IF i = 0 THEN 1 ELSE Q(i - 1) + 1
R(i) == Q(i)
K == INSTANCE N WITH e <- R(2), nv <- v
====
