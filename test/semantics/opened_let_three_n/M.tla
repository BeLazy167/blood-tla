---- MODULE M ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE c
Op(b) == LET g(a) == a + c IN LET h(a) == g(a) + c IN b + (h(1) + h(2))
====
