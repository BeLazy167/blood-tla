---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<>>
Next == x < 4 /\ x' = x + 1 /\ q' = Append(q, x)
Inv == q \in Seq(0..2)
====
