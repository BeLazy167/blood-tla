---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES msgs, n
Init == msgs = {} /\ n = 0
Next == n < 6 /\ n' = n + 1 /\ \E t \in {"p", "q"} : msgs' = msgs \cup {[t |-> t, b |-> n, v |-> [i \in 1..3 |-> n + i]]}
Ps(k) == {m \in msgs : m.t = "p" /\ m.b >= k}
Inv == Cardinality(Ps(0)) + Cardinality(Ps(3)) < 8 /\ (\A m \in Ps(2) : m.v[1] > 2) /\ (Ps(5) = {} \/ Ps(1) # {})
====
