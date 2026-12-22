---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x \in {SubSeq(<<1, 2>>, 1, 1), <<3>>}
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
