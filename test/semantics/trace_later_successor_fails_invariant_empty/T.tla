---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, n
Init == x = 0 /\ n = 0
Next == TRUE /\ ((x' = x + 1 /\ n' = n) \/ (x = 1 /\ x' = 9 /\ n' = [[i \in 1..n |-> i] EXCEPT !["a"] = 1]))
Inv == IF x = 2 THEN Head(<<>>) = 1 ELSE TRUE
====
