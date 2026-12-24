---- MODULE M ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE c
Op(b) == [i \in 0..3 |-> LET g(a) == a + c IN g(1) + g(i) + b][1] + b
====
