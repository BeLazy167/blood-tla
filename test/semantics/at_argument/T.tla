---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES f, g, r
Use(x, y) == [g EXCEPT !.a = x + y].a
Init == f = [a |-> 1, b |-> 2] /\ g = [a |-> 5, b |-> 7] /\ r = 0
Next == f' = [f EXCEPT !.a = (@ + 1) % 3] /\ g' = [g EXCEPT !.a = 5 + ((@ + 1) % 3)]
        /\ r' = [f EXCEPT !.a = Use(@ + 1, 3)].a
Inv == r < 5
====
