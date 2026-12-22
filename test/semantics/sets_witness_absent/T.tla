---- MODULE T ----
\* The part of the \A for a member that is not there is not looked at.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Next == \/ x < 2 /\ x' = x + 1 /\ S' \in {S, S \cup {x}}
        \/ x = 2 /\ (\A q \in S : \E r \in 1..2 : r > q) /\ x' = 3 /\ S' = S
====
