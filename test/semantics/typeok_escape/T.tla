---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = 2 /\ y' = y
TypeOK == x \in 0..1
====
