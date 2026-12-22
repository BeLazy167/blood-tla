---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m, n
Init == m = <<>> /\ n = 0
Next == /\ n < 4
        /\ n' = n + 1
        /\ \/ \E k \in DOMAIN m : m' = [m EXCEPT ![k] = n]
           \/ \E k \in 1..3 : m' = m @@ (k :> 0)
Inv == \A k \in DOMAIN m : m[k] < 4
====
