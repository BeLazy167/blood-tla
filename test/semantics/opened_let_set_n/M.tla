---- MODULE M ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE c
Op(b) == LET g(a) == a > c IN b + (Cardinality({i \in 0..5 : g(i)}))
====
