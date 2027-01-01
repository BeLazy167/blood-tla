---- MODULE T ----
EXTENDS Integers, TLC
CONSTANTS m1, m2
VARIABLES c, n
Init == c = m1 /\ n = 0
Next == \/ n < 2 /\ n' = n + 1 /\ c' = c
        \/ c \in SUBSET {m1, m2} /\ n' = 5 /\ c' = c
====
