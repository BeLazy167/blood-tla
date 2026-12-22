---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences
VARIABLES x, n, r
Init == x = {[a |-> 1, b |-> <<5, 6>>]} /\ n = 0 /\ r = 0
Next == /\ n < 6 /\ n' = n + 1
        /\ x' = IF n < 4 THEN {[a |-> i, b |-> <<(i * 37 + n) % 1000, n>>] : i \in 1..(n + 1)} ELSE <<[a |-> n, b |-> <<(n * 37) % 1000, n>>]>>
        /\ r' = Cardinality(x)
====
