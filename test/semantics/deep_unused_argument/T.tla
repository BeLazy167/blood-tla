---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE F(_, _)
F(n, z) == IF n = 0 THEN 0 ELSE 1 + F(n - 1, z)
VARIABLES x, q
Init == x = 0 /\ q = <<>>
Next == x < 4 /\ x' = F(x, Head(q)) + 1 /\ UNCHANGED q
Inv == x < 5
====
