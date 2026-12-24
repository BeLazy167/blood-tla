---- MODULE M ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE c
Op(b) == LET g(a) == a + c IN b + (IF \A i \in 0..2 : g(i) >= c THEN g(3) ELSE 0)
====
