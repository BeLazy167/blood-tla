---- MODULE T ----
EXTENDS Integers
VARIABLES x, n
Init == x \in -7..7 /\ n = 0
Next == \/ n = 0 /\ x \div 2 < -3 /\ n' = 1 /\ x' = x
        \/ n = 0 /\ x \div 3 >= -2 /\ n' = 2 /\ x' = x
        \/ n = 0 /\ x \div 7 = -1 /\ n' = 3 /\ x' = x
====
