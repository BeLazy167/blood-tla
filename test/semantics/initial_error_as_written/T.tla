---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x \in 0..9 /\ y = SUBSET (1..2)
Next == UNCHANGED <<x, y>>
Inv == x # 6 \/ 1 \div 0 = 1
====
