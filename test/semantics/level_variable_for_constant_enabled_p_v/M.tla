---- MODULE M ----
EXTENDS Integers
VARIABLES c, v
CONSTANT k
D == c
DD == D
KD == k
RECURSIVE R(_), RV(_)
R(i) == IF i = 0 THEN 1 ELSE R(i - 1) + k
RV(i) == IF i = 0 THEN c ELSE RV(i - 1)
K == INSTANCE N WITH e <- (IF ENABLED (c' = 1) THEN 1 ELSE 2), nv <- v
====
