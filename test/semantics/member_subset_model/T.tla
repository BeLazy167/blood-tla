---- MODULE T ----
EXTENDS Integers, TLC
CONSTANTS m1, m2
VARIABLES c, n
Init == c = m1 /\ n = 0
Next == n < 2 /\ c' = c /\ n' = IF c \in SUBSET (0..1) THEN 5 ELSE n + 1
====
