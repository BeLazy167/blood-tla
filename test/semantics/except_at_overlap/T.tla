---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
f == [a |-> [b |-> 1]]
Inv == [f EXCEPT !.a = [b |-> 2], !.a.b = @+3].a.b = 4+x
====
