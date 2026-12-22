---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, q, r
Init == x \in -5..6 /\ y \in 1..4 /\ q = 0 /\ r = 0
Next == q' = x \div y /\ r' = x % y /\ UNCHANGED <<x, y>>
Inv == (q = 0 /\ r = 0) \/ (q * y + r = x /\ r < y)
====
