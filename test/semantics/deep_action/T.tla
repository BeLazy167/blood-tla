---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x
RECURSIVE Step(_)
Step(n) == IF n = 0 THEN x' = x ELSE x' = x + n \/ Step(n - 1)
Init == x = 0
Next == x < 6 /\ Step(2)
====
