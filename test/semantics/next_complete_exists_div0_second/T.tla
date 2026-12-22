---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 /\ \E i \in {1, 2} : (i = 1 \/ 1 \div (i - 2) = 0)
====
