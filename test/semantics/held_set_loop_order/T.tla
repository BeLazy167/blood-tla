---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES msgs, last
Init == last = 0 /\ msgs = {[t |-> x, b |-> y, v |-> <<z, 7 - z>>] : x \in {"q", "p"}, y \in {5, 1}, z \in {0, 6}}
Next == \E m \in msgs : last' = m.v[1] + m.b /\ msgs' = msgs \ {m}
Inv == ~(last = 5 /\ Cardinality(msgs) = 5)
====
