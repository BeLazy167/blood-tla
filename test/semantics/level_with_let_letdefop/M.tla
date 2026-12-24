---- MODULE M ----
EXTENDS Integers
VARIABLE c
D == c
E(b) == c
K == INSTANCE N WITH e <- LET q(a) == E(a) IN q(1) + 1
====
