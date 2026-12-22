---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES f, g, q
In(Op(_, _), s) == [g EXCEPT !.a = SortSeq(s, Op)[1]].a
Init == f = [a |-> 0, b |-> 2] /\ g = [a |-> 0] /\ q = <<0, 1, 2, 3>>
Next == f' = [f EXCEPT !.a = (@ + 1) % 3, !.b = In(LAMBDA k, l : (k + @) % 4 < (l + @) % 4, q)] /\ g' = [g EXCEPT !.a = (@ + 1) % 4] /\ q' = q
Inv == f.b < 4
====
