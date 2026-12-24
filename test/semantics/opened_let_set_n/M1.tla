---- MODULE M1 ----
EXTENDS Integers
VARIABLE c
K(p) == INSTANCE M WITH c <- p * 2 + c
====
