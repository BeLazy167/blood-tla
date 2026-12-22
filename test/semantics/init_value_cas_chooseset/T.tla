---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Id(p) == p
Init == x \in (CHOOSE s \in {{<<0>>, <<1>>}} : TRUE)
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
