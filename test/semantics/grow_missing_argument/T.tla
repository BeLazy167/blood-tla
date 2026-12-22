---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m, n
Init == m = (1 :> 2) /\ n = 0
Next == n' = n + 1 /\ m' = m @@ (n :> m[n + 1])
====
