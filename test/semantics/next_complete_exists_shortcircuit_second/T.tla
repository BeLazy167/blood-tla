---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 /\ \E i \in {1, 2} : (IF i = 1 THEN TRUE ELSE 1 \div 0 = 0)
====
