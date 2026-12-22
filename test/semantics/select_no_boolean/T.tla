---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE q
Init == q = <<1, 2>>
Next == q' = SelectSeq(q, LAMBDA u : u)
====
