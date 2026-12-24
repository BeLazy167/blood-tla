---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x
I(p) == INSTANCE M WITH c <- p + x
Init == x = 0
Next == x' = 1 /\ PrintT([<<10, 20>> EXCEPT ![1] = LET G(z) == z + @ IN [<<1, 2>> EXCEPT ![2] = I(1)!Ap(G, 5)][2]])
====
