---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ IF x = 0 THEN TRUE \/ 1 \div 0 = 1 ELSE TRUE \/ TRUE
Inv == x < 2
====
