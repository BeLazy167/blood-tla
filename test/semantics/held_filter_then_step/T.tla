---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES msgs, n
Init == n = 0 /\ msgs = {[t |-> x, b |-> y, v |-> <<z, 9 - z>>] : x \in {"q", "p"}, y \in {5, 1}, z \in {0, 6}}
Next == \E m \in {x \in msgs : x.v[1] = 6} : n' = m.b + n /\ msgs' = msgs \ {m}
Inv == n # 7 \/ Cardinality(msgs) # 5
====
