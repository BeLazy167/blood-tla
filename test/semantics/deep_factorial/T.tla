---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE F(_)
F(n) == IF n = 0 THEN 1 ELSE n * F(n - 1)
VARIABLES x, y
Init == x = 0 /\ y = 1
Next == x < 8 /\ x' = x + 1 /\ y' = F(x + 1)
Inv == y = F(x)
====
