---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Next == (x = 0 \/ y = 0) /\ x' = 0 /\ y' = 0
Init == x = 0 /\ y = 0
====
