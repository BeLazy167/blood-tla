---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = -2
Next == x' = 5 % y /\ y' = y
====
