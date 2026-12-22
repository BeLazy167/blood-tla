---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES h, y
Init == h \in {<<1, 2, 3, 4, 5, 6, 7, 8, 9>>, <<{1}>>} /\ y = 0
Next == h' = h /\ y' = y + 1
Test(Op(_), v) == (\A i \in 1..Len(h) : i < 9) \/ Op(v)
Inv == Test(LAMBDA a : a # y, 2)
====
