---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES msgs, n
Init == n = 0 /\ msgs = {[b |-> 1, v |-> <<7, 1>>], [c |-> 2, v |-> <<7, 2>>]}
Next == \E m \in msgs : m.b < 3 /\ n' = n + 1 /\ UNCHANGED msgs
====
