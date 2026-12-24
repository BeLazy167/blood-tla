---- MODULE M ----
EXTENDS Integers
VARIABLE v
RECURSIVE R(_)
R(i) == IF i = 0 THEN 1 ELSE R(i - 1) + 1
K == INSTANCE N WITH e <- R(2), nv <- v
====
