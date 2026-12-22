---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES msgs, k
Init == msgs = {} /\ k = 0
Next == \/ k < 4 /\ k' = k + 1 /\ \E x \in {"p", "q"} : msgs' = msgs \cup {[t |-> x, b |-> k, v |-> <<k, k>>]}
        \/ LET S == {m \in msgs : m.t = "p" /\ m.b = k - 1} IN Cardinality(S) >= 1 /\ k' = k - 1 /\ msgs' = msgs \ S
Inv == ~\E m \in msgs : m.t = "q" /\ m.b = 3
====
