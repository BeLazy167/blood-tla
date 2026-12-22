---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..4
Next == \/ x = 0 /\ x' = 1
        \/ x = 1 /\ x' \in {0, 6}
        \/ x = 3 /\ x' = 1 \div 0
        \/ x = 4 /\ x' = 7
Inv == x # 7
====
