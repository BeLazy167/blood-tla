---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE F(_)
F(n) == IF n = 0 THEN 0 ELSE 1 + F(n - 1)
VARIABLES x, y
Init == x = 0 /\ (y = 0 \/ y = "a")
Next == x < 3 /\ x' = x + 1 /\ y' = IF x = 2 THEN F(y) ELSE y
====
