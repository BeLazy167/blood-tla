---- MODULE T ----
\* Conditions on the members of a set, of which some depend on x.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Next == x < 6 /\ x' = x + 1 /\ S' = IF \A q \in S : q < x + 1 THEN S \cup {(x * 3) % 7} ELSE IF \E q \in S : q = x THEN {q \in S : q > x} ELSE S \ {x + 1}
====
