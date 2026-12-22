---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..4
Next == \/ x = 0 /\ x' \in {1, 5}
        \/ x = 1 /\ (x' = 6 \/ x' = 8 \/ x' = 1 \div 0)
        \/ x = 3 /\ x' = 7
Inv == x # 7
====
