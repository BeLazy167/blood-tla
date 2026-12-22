---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES q
Init == q = <<>>
Next == Len(q) < 7 /\ \E i \in 0..3 : q' = Append(q, i)
Inv == q # <<>> => q[1] \in 0..3 /\ q[Len(q)] < 4
====
