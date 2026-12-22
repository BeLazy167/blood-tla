---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == [a |-> 1 \div x, b |-> 2].b = 2 /\ x' = 1 /\ y' = y
====
