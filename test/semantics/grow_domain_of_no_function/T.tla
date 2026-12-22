---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m, n
Init == n = 0 /\ m = ("a" :> 1)
Next == n' = n + 1 /\ \E k \in DOMAIN m : m' = IF n = 2 THEN m[k] ELSE m @@ ("b" :> n)
====
