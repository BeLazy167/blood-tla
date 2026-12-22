---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES f, g, r
t == <<[a |-> 3, b |-> 4], [a |-> 5, b |-> 6]>>
Init == f = [a |-> 1, b |-> 2] /\ g = [a |-> 5, b |-> 7] /\ r = 0
Next == f' = [f EXCEPT !.a = (@ + 1) % 3] /\ g' = [g EXCEPT !.a = 5 + ((@ + 1) % 3)]
        /\ r' = [f EXCEPT !.a = LET h(k) == @ + k IN [t EXCEPT ![1].a = h(1), ![2] = [@ EXCEPT !.b = h(2)]][2].b].a
Inv == r < 9
====
