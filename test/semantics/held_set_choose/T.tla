---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES msgs, x
Init == msgs = {} /\ x = 0
Next == \/ \E i \in 0..3 : msgs' = msgs \cup {[t |-> "p", b |-> i, v |-> <<3 - i, 1>>]} /\ x' = x
        \/ msgs # {} /\ LET m == CHOOSE m \in msgs : \A o \in msgs : m.v[1] >= o.v[1] IN x' = m.b /\ msgs' = msgs \ {m}
Inv == x < 4
====
