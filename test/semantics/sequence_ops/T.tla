---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE q
Init == q = <<3, 1, 2>>
Next == \/ q' = Tail(q) \o <<Head(q)>>
        \/ q' = SelectSeq(q, LAMBDA e : e # 3) \o <<3>>
        \/ q' = SubSeq(q, 2, 3) \o SubSeq(q, 1, 1)
Inv == q # <<2, 3, 1>>
====
