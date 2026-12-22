---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..4
\* The fifth successor breaks Inv, and three more come after it
Next == \/ x = 0 /\ x' = 0
        \/ x = 1 /\ x' \in 5..12
Inv == x # 9
====
