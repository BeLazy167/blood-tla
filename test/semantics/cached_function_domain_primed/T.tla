---- MODULE T ----
EXTENDS Integers
VARIABLE x
F == [i \in 1..x |-> i]
Init == x = 1
Next == /\ x' = 2
        /\ DOMAIN F' = DOMAIN F
Inv == x = 1
====
