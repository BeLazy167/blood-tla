---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Id(p) == p
Init == x \in (Id({<<0>>, <<1>>}))
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
