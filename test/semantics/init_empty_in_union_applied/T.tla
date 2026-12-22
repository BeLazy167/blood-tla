---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES q, n
Init == q \in UNION {[1..k -> {1, 2}] : k \in 0..1} /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ q' = IF n = 0 THEN q ELSE <<q[1]>>
====
