---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..3
Next == \/ x = 0 /\ x' = 1
        \/ x = 1 /\ x' \in {0, 4, 5}
        \/ x = 3 /\ x' = 1 \div 0
Inv == x # 5
====
