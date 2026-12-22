---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE F(_)
F(n) == IF n = 0 THEN 0 ELSE IF PrintT(n) THEN F(n - 1) ELSE 9
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1 + F(x)
====
