---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES msgs, n
Init == msgs = {} /\ n = 0
Next == n < 4 /\ n' = n + 1 /\ \E k \in 0..1 : msgs' = msgs \cup {[t |-> "p", b |-> n, v |-> <<k, n>>], [t |-> "q", b |-> k, v |-> <<n, k>>]}
Inv == Cardinality(msgs) < 7
====
