---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE F(_)
F(n) == LET bad == CHOOSE z \in {} : TRUE IN IF n = 0 THEN 0 ELSE IF n = 7 THEN bad ELSE 1 + F(n - 1)
VARIABLE x
Init == x = 0
Next == x < 6 /\ x' = F(x) + 1
====
