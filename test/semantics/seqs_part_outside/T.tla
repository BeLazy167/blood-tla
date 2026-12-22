---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<7, 8, 9>>
Next == x < 4 /\ x' = x + 1 /\ q' = IF x = 3 THEN SubSeq(q, 1, x) ELSE IF x = 2 THEN Tail(q) ELSE SubSeq(q, x + 1, x) \o q
====
