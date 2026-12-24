---- MODULE M ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE c
Ap(G(_), a) == G(a)
Ap2(G(_, _), a) == G(a, c)
Op(b) == LET g(a) == a > c IN b + Len(SelectSeq(<<1, 5, 9>>, g))
====
