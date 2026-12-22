---- MODULE T ----
\* The record without the field n would be an error, but it is never in S when the filter is worked out.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Messages == [k : {"v"}, n : 0..2] \cup [k : {"e"}]
Next == \/ x < 3 /\ S' = S \cup {[k |-> "v", n |-> x]} /\ x' = x + 1
        \/ x = 3 /\ x' = Cardinality({m \in S : m.n > 0}) + 3 /\ S' = S
        \/ x = 5 /\ x' = 6 /\ S' = S \cup {[k |-> "e"]}
====
