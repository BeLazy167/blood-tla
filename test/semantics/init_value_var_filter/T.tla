---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x \in {i \in {<<0>>, <<1>>} : TRUE}
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
