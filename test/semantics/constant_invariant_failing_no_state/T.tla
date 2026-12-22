---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0 /\ x = 1
Next == UNCHANGED x
Inv == 1 \div 0 = 1
====
