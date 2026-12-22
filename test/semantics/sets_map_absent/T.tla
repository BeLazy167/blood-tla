---- MODULE T ----
\* The map fails for 2, which is in S only at the end.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Next == \/ x < 2 /\ S' = S \cup {x} /\ x' = x + 1
        \/ x = 2 /\ S' = {6 \div (2 - q) : q \in S} /\ x' = 3
        \/ x = 3 /\ S' = S \cup {2} /\ x' = 4
        \/ x = 4 /\ S' = {6 \div (2 - q) : q \in S} /\ x' = 5
====
