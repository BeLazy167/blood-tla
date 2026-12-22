---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES msgs, n
Init == msgs = {} /\ n = 0
Send(t) == n < 4 /\ n' = n + 1 /\ msgs' = msgs \cup {[t |-> t, b |-> n, v |-> [i \in 1..2 |-> n + i]]}
Get == \E m \in msgs : m.t = "p" /\ m.b < 2 /\ n' = n /\ msgs' = msgs \ {m}
Next == Send("p") \/ Send("q") \/ Get
Inv == \A m \in msgs : m \in Msg
====
