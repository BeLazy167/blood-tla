---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Id(p) == p
Init == x \in ([i \in {1} |-> {<<0>>, <<1>>}][1])
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
