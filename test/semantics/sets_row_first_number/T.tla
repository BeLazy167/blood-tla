---- MODULE T ----
\* 0 is the value of an unused place, and in S only at times.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {300} /\ x = 0
Next == x < 8 /\ x' = x + 1 /\ S' = (IF 0 \in S THEN S \ {0} ELSE IF 0 \notin S /\ x % 3 = 2 THEN S \cup {0} ELSE S) \cup {(x * 71) % 301}
====
