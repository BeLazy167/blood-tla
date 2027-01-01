---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x \in {-2000000000, 2000000000} /\ y = 2
Next == y > -2 /\ y' = y - 1 /\ x' = IF y = 0 THEN x ELSE x \div y
====
