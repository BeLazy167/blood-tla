---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..3
\* 0 has only a successor outside, which is no deadlock; 1 has none
Next == \/ x = 0 /\ x' = 9
        \/ x = 2 /\ x' = 1 \div 0
        \/ x = 3 /\ x' = 4
C == x < 5
Inv == x # 4
====
