---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES msgs, n
Init == n = 0 /\ msgs = {[t |-> "p", b |-> 1, v |-> <<1, 7>>]}
Next == n < 3 /\ n' = n + 1 /\ msgs' = msgs \cup {[t |-> "q", b |-> n, v |-> <<7, n>>]}
Inv == \A m \in msgs : 6 \div m.v[2] < 9
====
