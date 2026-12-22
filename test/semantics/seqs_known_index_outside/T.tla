---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, y, q
Init == x = 0 /\ y = 0 /\ q = <<3, 4, 5>>
Next == x < 5 /\ x' = x + 1 /\ y' = q[2] /\ q' = IF x = 1 THEN <<6>> ELSE Append(q, x)
====
