---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m, n
Init == m = [x \in {} |-> 0] /\ n = 0
Next == n < 4 /\ n' = n + 1 /\ (m' = [m EXCEPT !["a"] = n] \/ m' = m @@ ("a" :> n))
Inv == "a" \in DOMAIN m => m["a"] < 4
====
