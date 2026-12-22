---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m
Init == m = <<2, 1>>
Next == \/ \E k \in DOMAIN m : m[k] > 0 /\ m' = [m EXCEPT ![k] = @ - 1]
        \/ Len(m) < 3 /\ m' = Append(m, 1)
Inv == Len(m) < 4
====
