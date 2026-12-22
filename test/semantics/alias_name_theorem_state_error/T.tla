---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
THEOREM T1 == x = 0
Init == x = 0
Next == x' = (x + 1) % 3
Inv == x < 1 \/ 1 \div 0 = 1
====
