---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x \in {-3, 0, 5} /\ y = 2
Next == y > -1 /\ y' = (IF y = 1 THEN -1 ELSE y - 1) /\ x' = x
Inv == y = 0 \/ x \div y < 100
====
