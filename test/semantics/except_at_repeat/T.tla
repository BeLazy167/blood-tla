---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
f == [a |-> 1]
Inv == [f EXCEPT !.a = @+1, !.a = @+2].a = 3 + x
====
