---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m, n
Init == m = (1 :> 2) /\ n = 0
Next == n' = n + 1 /\ m' = IF n = 2 THEN ("a" :> 1) @@ m ELSE m @@ (n :> n)
====
