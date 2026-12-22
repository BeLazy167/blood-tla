---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q
Init == q = <<>>
Next == \/ Len(q) < 3 /\ \E x \in 1..3 : q' = Append(q, x)
        \/ q' = SortSeq(q, LAMBDA a, b : a < b)
Inv == q # <<3, 2, 1>>
====
