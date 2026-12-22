---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Lit(a, b) == 7
Ap(P(_, _)) == SortSeq(<<>>, P)
Init == x = 0
Next == UNCHANGED x
Inv == SortSeq(<<>>, Lit) = <<>>
====
