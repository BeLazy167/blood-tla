---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x \in 1..90 /\ y \in {x, 200}
Next == x' = y /\ y' = y
C == x + y < 150
Spec == Init /\ [][Next]_<<x, y>> /\ WF_<<x, y>>(Next)
P == []<>(x = y)
====
