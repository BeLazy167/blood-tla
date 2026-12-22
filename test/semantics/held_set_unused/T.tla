---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Msg == [t : {"p", "q"}, b : 0..7, v : [1..2 -> 0..7]]
VARIABLES msgs, n
Init == n = 0 /\ msgs = {[t |-> "p", b |-> 1, v |-> <<1, 7>>]}
Next == n < 3 /\ LET z == CHOOSE m \in msgs : m.b = 9 IN n' = n + 1 /\ msgs' = IF n = 9 THEN {z} ELSE msgs
====
