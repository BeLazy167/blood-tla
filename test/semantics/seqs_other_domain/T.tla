---- MODULE T ----
\* A sequence of two is no function on 0..1, and one of three is none on {1, 3, 5}.
EXTENDS Integers, Sequences
VARIABLES q, x
Init == q = <<>> /\ x = 0
Next ==
  /\ x < 4
  /\ \E v \in 0..3 : q' = Append(q, (v * 97 + x + (IF q = <<>> THEN 0 ELSE q[1])) % 401)
  /\ x' = IF q \in [0..1 -> 0..400] \/ q \in [{1, 3, 5} -> 0..400] THEN 4 ELSE x + 1
====
