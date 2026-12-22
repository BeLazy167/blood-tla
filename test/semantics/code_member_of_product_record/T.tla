---- MODULE T ----
EXTENDS Integers
VARIABLES r, n
Init == r = [a |-> 1, b |-> 2] /\ n = 0
Next == \/ n < 2 /\ n' = n + 1 /\ r' = [r EXCEPT !.a = n]
        \/ n = 2 /\ r \in Nat \X Nat /\ n' = 0 /\ r' = r
====
