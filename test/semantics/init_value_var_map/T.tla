---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x \in {<<i>> : i \in 0..1}
Next == x' = x
Spec == Init /\ [][Next]_x
Inv == x[9] = 1
====
