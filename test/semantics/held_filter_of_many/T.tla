---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES msgs, n
Init == n = 0 /\ msgs = {[a |-> x, b |-> <<y, x>>] : x \in 0..8, y \in 0..8}
Next == n < 3 /\ n' = n + 1 /\ \E m \in {x \in msgs : x.b[1] + x.a = 15 - n} : msgs' = msgs \ {m}
Inv == Cardinality({x \in msgs : x.a > 0}) > 69
====
