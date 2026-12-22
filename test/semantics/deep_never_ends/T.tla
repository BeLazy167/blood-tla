---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE F(_)
F(n) == IF n = 3 THEN 0 ELSE F(n + 1)
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = x + 1 /\ y' = F(x)
====
