---- MODULE T ----
EXTENDS Integers, Sequences, Bags
VARIABLES f, g, q
In(Op(_), s) == [g EXCEPT !.a = BagCardinality(BagOfAll(Op, s) (-) SetToBag({0, 1}))].a
Init == f = [a |-> 0, b |-> 2] /\ g = [a |-> 0] /\ q = SetToBag(0..3)
Next == f' = [f EXCEPT !.a = (@ + 1) % 3, !.b = In(LAMBDA k : IF k < @ THEN 0 ELSE k, q)] /\ g' = [g EXCEPT !.a = (@ + 1) % 4] /\ q' = q
Inv == f.b < 9
====
