---- MODULE T ----
EXTENDS Integers
VARIABLES r, n
Init == r = [a |-> 1, b |-> 2] /\ n = 0
Next == \/ n < 2 /\ n' = n + 1 /\ r' = [r EXCEPT !.a = n]
        \/ r \in [a : Nat, c : Nat] /\ n' = 0 /\ r' = r
        \/ r \in [a : Nat, b : 0..1] /\ n' = 0 /\ r' = r
        \/ r \in [a : 0..0, b : Nat] /\ n' = 2 /\ r' = r
====
