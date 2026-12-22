---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x
Init == x = 0
Next == x < 5 /\ x' = LET RECURSIVE G(_) 
                       G(n) == IF n = 0 THEN 1 ELSE G(n - 1) + (IF x > 2 THEN 0 ELSE 1) IN G(x) + (IF x > 2 THEN x ELSE 0)
====
