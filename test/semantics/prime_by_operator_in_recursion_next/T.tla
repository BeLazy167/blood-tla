---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
G(p) == p'
RECURSIVE F(_)
F(k) == IF k <= 0 THEN G(x) ELSE F(k - 1)
Init == x = 0 /\ y = 0
Next == (x < 3 /\ x' = x + 1 /\ y' = F(x + 1))
     \/ (x = 3 /\ UNCHANGED <<x, y>>)
Inv == y = x
====
