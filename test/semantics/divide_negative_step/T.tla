---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 3
Next == x > -3 /\ x' = x - 1 /\ (x = 0 \/ 7 \div x > -100)
====
