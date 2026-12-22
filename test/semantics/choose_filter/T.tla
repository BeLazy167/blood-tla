---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == (CHOOSE i \in {j \in 0..1 : j = 0 \/ 1 \div 0 = 0} : TRUE) = 0
====
