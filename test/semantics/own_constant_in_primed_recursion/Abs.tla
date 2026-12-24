---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, n
RECURSIVE F(_)
F(k) == IF k <= 0 THEN a ELSE F(k - 1)
Can == ENABLED (a' = 1 /\ n' = 1 /\ (F(n))' = 1)
====
