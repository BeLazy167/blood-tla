---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, n
RECURSIVE F(_)
F(k) == IF k <= 0 THEN a' ELSE F(k - 1)
Step == a' = 1 /\ F(n) = 1 /\ UNCHANGED n
Spec == a = 0 /\ [][Step]_a /\ WF_a(Step)
====
