---- MODULE M ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE c
Op(b) == LET g(a) == a + c IN b + (g(1) + g(2))
====
