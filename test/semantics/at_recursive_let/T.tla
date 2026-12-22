---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES f, g, r

Init == f = [a |-> 1, b |-> 2] /\ g = [a |-> 5, b |-> 7] /\ r = 0
Next == f' = [f EXCEPT !.a = (@ + 1) % 3] /\ g' = [g EXCEPT !.a = 5 + ((@ + 1) % 3)]
        /\ r' = [f EXCEPT !.a = LET RECURSIVE s(_) s(k) == IF k = 0 THEN @ ELSE 1 + s(k - 1) IN [g EXCEPT !.a = s(3)].a].a
Inv == r < 8
====
