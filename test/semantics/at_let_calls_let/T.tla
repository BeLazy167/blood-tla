---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES f, g, r

Init == f = [a |-> 1, b |-> 2] /\ g = [a |-> 5, b |-> 7] /\ r = 0
Next == f' = [f EXCEPT !.a = (@ + 1) % 3] /\ g' = [g EXCEPT !.a = 5 + ((@ + 1) % 3)]
        /\ r' = [f EXCEPT !.a = LET h(k) == @ + k  d == h(20)  i(k) == h(k) + d IN [g EXCEPT !.a = i(10) + d].a].a
Inv == r < 50
====
