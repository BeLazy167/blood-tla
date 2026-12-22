---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES next, at
RECURSIVE Last(_)
Last(n) == IF next[n] = 0 THEN n ELSE Last(next[n])
Init == next = [i \in 1..4 |-> 0] /\ at = 1
Next == \/ \E i, j \in 1..4 : i < j /\ next[i] = 0 /\ next' = [next EXCEPT ![i] = j] /\ at' = Last(1)
        \/ at' = Last(at) /\ UNCHANGED next
Inv == Last(1) >= 1 /\ at \in 1..4
====
