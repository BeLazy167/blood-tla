---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
G(p) == p'
Ap(Op(_), q) == DOMAIN (Op(q) :> 1)
Init == x = 0 /\ y = {0}
Next == (x = 0 /\ x' = 1 /\ y' = Ap(G, x + 0))
     \/ (x = 1 /\ x' = 1 /\ y' = {0})
Inv == y = {0}
====
