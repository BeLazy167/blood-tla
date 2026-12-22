---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m, last
Init == m = (3 :> 1) @@ (1 :> 2) @@ (2 :> 5) /\ last = 0
Next == \E k \in DOMAIN m : m[k] > 0 /\ m' = [m EXCEPT ![k] = @ - 1] /\ last' = k
Inv == ~(last = 2 /\ m[2] = 3)
====
