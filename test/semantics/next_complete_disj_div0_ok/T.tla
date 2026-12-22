---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 /\ (TRUE \/ 1 \div 0 = 1)
====
