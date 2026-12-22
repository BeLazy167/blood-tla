---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<>>
Next == x < 11 /\ x' = x + 1 /\ q' = Append(q, x % 2)
====
