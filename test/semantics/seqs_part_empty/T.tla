---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<7>>
Next == x < 4 /\ x' = x + 1 /\ q' = q \o SubSeq(q, x + 5, x)
====
