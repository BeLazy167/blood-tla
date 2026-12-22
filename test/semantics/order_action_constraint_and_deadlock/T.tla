---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..3
Next == \/ x = 0 /\ x' \in 4..8
        \/ x = 1 /\ x' = 0
        \/ x = 3 /\ x' = 8
A == x' < 7
Inv == x # 8 \/ PrintT(<<"outside", x>>)
====
