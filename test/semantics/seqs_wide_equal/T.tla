---- MODULE T ----
\* Two sequences in several words that differ in their first element only.
EXTENDS Integers, Sequences
VARIABLES q, r, x
Init == q = <<5, 300, 17, 400, 8, 12, 0>> /\ r = <<6, 300, 17, 400, 8, 12, 0>> /\ x = 0
Next ==
  /\ x < 5 /\ x' = IF q = r THEN 9 ELSE x + 1
  /\ \/ q' = [q EXCEPT ![3] = (@ * 97 + x) % 401] /\ r' = [r EXCEPT ![3] = (@ * 97 + x) % 401]
     \/ Len(q) < 9 /\ q' = Append(q, (q[3] * 7) % 401) /\ r' = Append(r, (r[3] * 7) % 401)
====
