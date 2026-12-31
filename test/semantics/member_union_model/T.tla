---- MODULE T ----
EXTENDS Integers, TLC
CONSTANTS m1, m2
VARIABLES c, n
Init == c = m1 /\ n = 0
Next == n < 2 /\ c' = c /\ PrintT(c \in UNION {{m1}, {m2}}) /\ n' = IF n = 1 /\ c \in UNION {SUBSET {m1}, SUBSET {m2}} THEN 5 ELSE n + 1
====
