---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE q
Init == q = <<1, 2>>
Next == q' = SortSeq(q, LAMBDA a, b : a + b)
====
