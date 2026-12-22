---- MODULE T ----
\* The kind is looked at first, so the missing field is no error.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Messages == [k : {"v"}, n : 0..2] \cup [k : {"e"}]
Next == \/ x < 2 /\ S' = S \cup {IF x = 0 THEN [k |-> "v", n |-> 1] ELSE [k |-> "e"]} /\ x' = x + 1
        \/ x = 2 /\ x' = 3 /\ S' = {m \in S : m.k = "v" /\ m.n > 0}
====
