---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets
CONSTANT m1
VARIABLES q, n, s, r
Init == q = <<[a |-> 1, b |-> {5}], [a |-> 2, c |-> 7]>> /\ n = 0 /\ s = {1} /\ r = 0
Next == /\ n < 14 /\ n' = n + 1 /\ r' = Cardinality(s)
        /\ q' = <<IF n % 2 = 0 THEN [a |-> n, b |-> {n, n + 1, (n * n) % 40}] ELSE [b |-> {n}], IF n % 3 = 0 THEN m1 ELSE <<n>>>>
        /\ s' = q[1].b \cap (0..9)
Inv == r < 4
====
