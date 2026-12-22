---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, y, q
Init == x = 0 /\ y = 0 /\ q = <<3>>
Next == x < 5 /\ x' = x + 1 /\ y' = Head(q) /\ q' = IF x = 2 THEN <<>> ELSE Append(q, x)
====
