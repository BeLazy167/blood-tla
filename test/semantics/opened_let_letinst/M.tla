---- MODULE M ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE c
Ap(G(_), a) == G(a)
Ap2(G(_, _), a) == G(a, c)
Op(b) == LET g(a) == LET h(z) == a + z + c IN h(1) + h(2) IN b + g(1)
====
