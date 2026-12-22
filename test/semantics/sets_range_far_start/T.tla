---- MODULE T ----
\* The range starts at 0 or far behind its end.
EXTENDS Integers, FiniteSets
VARIABLES S, x, y
Init == S = {} /\ x = 0 /\ y = 0
Next == x < 5 /\ x' = x + 1 /\ y' = (y + 3) % 7 /\ S' = {q \in (x * 40)..(y * 9) : q \notin S}
====
