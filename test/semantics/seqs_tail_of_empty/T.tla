---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<1, 2>>
Next == x < 5 /\ x' = x + 1 /\ q' = Tail(q)
====
