---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE r
Init == r = [a |-> <<1, 2>>, b |-> [i \in 0..1 |-> i]]
Next == \/ r.a[1] < 3 /\ r' = [r EXCEPT !.a[1] = @ + 1, !.b[0] = @ + r.a[2]]
        \/ r' = [r EXCEPT !.b[1] = 1 - @, !.b[1] = @ + 0]
====
