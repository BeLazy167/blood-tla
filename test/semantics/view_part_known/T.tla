---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = (x + 1) % 7 /\ y' = (y + x) % 5
\* The first 64 numbers of the set are the same in every state, so the code knows their bits ahead
See == <<{i \in 0..100 : i < 3 \/ i = x + 70}, y>>
====
