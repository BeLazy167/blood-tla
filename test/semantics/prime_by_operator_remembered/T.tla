---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
G(p) == p'
H(q) == DOMAIN (G(q) :> 1)
Init == x = 0 /\ y = {0}
Next == (x = 0 /\ x' = 1 /\ y' = H(x + 0))
     \/ (x = 1 /\ x' = 1 /\ y' = {0})
Inv == y = {0}
====
