---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..3
\* 0 goes outside the constraint and breaks Inv there, 1 has no successor, 2 fails
Next == \/ x = 0 /\ x' = 9
        \/ x = 2 /\ x' = 1 \div 0
        \/ x = 3 /\ x' = 0
C == x < 5
Inv == x # 9
====
