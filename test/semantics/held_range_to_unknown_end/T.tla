---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q = <<>> /\ n = 0
Next == \/ Len(q) < 40 /\ q' = q \o q \o <<n>> /\ n' = n
        \/ \E i \in Len(q)-2 .. Len(q) : i > 0 /\ n < 2 /\ n' = n + 1 /\ q' = SubSeq(q, 1, i)
Inv == \A i \in 1..Len(q) : q[i] < 3
====
