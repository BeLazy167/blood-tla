---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x \in {<<0>>, <<0, 1>>, <<1>>}
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
