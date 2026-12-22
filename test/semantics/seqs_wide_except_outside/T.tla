---- MODULE T ----
\* EXCEPT at a place behind the end changes nothing.
EXTENDS Integers, Sequences
VARIABLES q, x
Init == q = <<5, 300, 17, 400, 8, 12, 0, 9>> /\ x = 0
Next ==
  /\ x < 9 /\ x' = x + 1
  /\ \/ q' = [q EXCEPT ![x] = (@ * 97 + x) % 401]
     \/ q # <<>> /\ q' = Tail([q EXCEPT ![x] = (q[1] * 7 + 77) % 401])
====
