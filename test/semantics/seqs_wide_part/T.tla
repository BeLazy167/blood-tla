---- MODULE T ----
\* SubSeq of a sequence in several words leaves nothing behind its end.
EXTENDS Integers, Sequences
VARIABLES q, x
Init == q = <<5, 300, 17, 400, 8, 12, 0, 9>> /\ x = 0
Next ==
  /\ x < 8 /\ x' = x + 1
  /\ \/ q' = IF 2 \in DOMAIN q THEN [q EXCEPT ![2] = (@ * 97 + x) % 401] ELSE q
     \/ Len(q) > 7 /\ q' = SubSeq(q, 1, 7 - x)
     \/ Len(q) > 3 /\ q' = SubSeq(q, 2, Len(q) - 1)
====
