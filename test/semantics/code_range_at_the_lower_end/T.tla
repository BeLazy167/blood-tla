---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = -2147483640 /\ y = 0
Next == y' = y + 1 /\ x' = x /\ x - y < 0
====
