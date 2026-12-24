---- MODULE T ----
EXTENDS Integers
VARIABLE r
ZFirst == [z |-> 0]
Upd(rec) == [rec EXCEPT !.a = @ + 1, !.a = @ * 2, !.missing = 99, !.b = @]
Init == r = [a |-> 1, b |-> 2, c |-> <<10, 20>>]
Next ==
    /\ r.a < 20
    /\ r' = [r EXCEPT !.a = @ + 1, !.a = @ * 2, !.c[1] = @ + 1, !.b = @]
Inv ==
    /\ Upd([z |-> 0, b |-> 5, a |-> 3]).a = 8
    /\ Upd([a |-> 1, b |-> 2]).a = 4
    /\ r.b = 2
====
