---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Seqs == UNION {[1..n -> {3, 5}] : n \in {3, 2}}
VARIABLES s, k
Init == k = 0 /\ s = CHOOSE q \in Seqs : q[2] = 5
Next == k < 3 /\ k' = k + 1 /\ s' = CHOOSE q \in {[1..n -> {3, 5}] : n \in {3, 2}} : s \in q \/ TRUE
====
