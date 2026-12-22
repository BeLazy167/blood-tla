---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT None
VARIABLES l, n
Lease == [node : 1..2, c : 0..3]
Init == l = [i \in 1..2 |-> None] /\ n = 0
Next == n < 3 /\ n' = n + 1 /\ \E i \in 1..2 : l' = [l EXCEPT ![i] = IF @ = None THEN [node |-> i, c |-> n] ELSE None]
Inv == \A i \in 1..2 : l[i] \in Lease \cup {None} /\ (l[i] # None => l[i].node = i /\ l[i].c < 3)
====
