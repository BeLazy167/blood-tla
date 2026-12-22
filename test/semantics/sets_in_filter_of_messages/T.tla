---- MODULE T ----
\* The messages with b >= n have not been sent, so n never becomes 99.
EXTENDS Integers
VARIABLES msgs, n
Init == msgs = {} /\ n = 0
Send(m) == msgs' = msgs \cup {m}
Next == \/ n < 5 /\ n' = n + 1 /\ \E v \in 0..3 : Send([t |-> "a", b |-> n, v |-> v, s |-> {[b |-> n, v |-> v]}])
        \/ n = 5 /\ (\E b \in 0..4, v \in 0..3 : [t |-> "a", b |-> b, v |-> v, s |-> {[b |-> b, v |-> v]}] \in {m \in msgs : m.b >= n}) /\ n' = 99 /\ msgs' = msgs
Inv == n # 99
====
