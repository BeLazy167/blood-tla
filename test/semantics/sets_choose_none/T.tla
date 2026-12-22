---- MODULE T ----
\* CHOOSE finds a member in all states but the last.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {0} /\ x = 1
Next == x < 5 /\ S' = S \cup {x} /\ x' = x + 1 /\ (CHOOSE q \in S : q >= IF x = 4 THEN 9 ELSE x - 1) \in Nat
====
