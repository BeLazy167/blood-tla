---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES f, g, q
Some(Op(_), s) == [g EXCEPT !.a = Len(SelectSeq(s, Op))].a
Init == f = [a |-> 0, b |-> 2] /\ g = [a |-> 0] /\ q = <<0, 1, 2, 3>>
Next == f' = [f EXCEPT !.a = (@ + 1) % 3, !.b = Some(LAMBDA k : k > @, q)] /\ g' = [g EXCEPT !.a = (@ + 1) % 4] /\ q' = q
Inv == f.b < 4
====
