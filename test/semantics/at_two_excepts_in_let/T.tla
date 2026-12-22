---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES f, g, r
Init == f = [a |-> 1] /\ g = [a |-> 5] /\ r = (1 :> 1)
Next == /\ f' = [f EXCEPT !.a = (@ + 1) % 3]
        /\ g' = [g EXCEPT !.a = ((@ + 1) % 3) + 5]
        /\ r' = ([f EXCEPT !.a = LET h(k) == @ + k IN [g EXCEPT !.a = (1 :> h(0))].a]).a
Inv == r[1] \in 0..2
====
