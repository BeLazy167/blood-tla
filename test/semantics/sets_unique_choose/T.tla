---- MODULE T ----
\* Unique-witness CHOOSE succeeds when one member passes and asks when two do.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 2}, {4, 6}, {8, 10}, {15}} /\ x = 0
One(S, Q(_)) == CHOOSE p \in S : Q(p) /\ \A q \in S : Q(q) => q = p
Next ==
    /\ x < 4
    /\ x' = x + 1
    /\ LET a == One(Z, LAMBDA p : (IF x = 3 THEN 5 ELSE 2 + x * 4) \in p)
           b == CHOOSE p \in Z : 15 \in p /\ \A q \in Z : q # p => ~(15 \in q)
       IN Z' = (Z \ {a}) \cup {IF x = 2 THEN {5, 12} ELSE IF 15 \in b THEN {(q + 5) % 16 : q \in a} ELSE a}
====
