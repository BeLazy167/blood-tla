---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y, m
Init == x = 0 /\ y = ("k" :> 0) /\ m = ("a" :> 1)
Next == LET d == ("k" :> x') @@ m IN
        \/ x < 2 /\ x' = x + 1 /\ y' = d /\ m' = m
        \/ x < 2 /\ x' = x + 2 /\ y' = d /\ m' = ("b" :> x) @@ m
        \/ x > 0 /\ \E v \in 0..1 : x' = v /\ y' = d /\ m' = m
Inv == y["k"] = x
====
