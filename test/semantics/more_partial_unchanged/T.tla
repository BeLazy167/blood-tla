---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
vs == <<x, y>>
Init == x = 0 /\ y = 0
Next == x' = 1 /\ UNCHANGED (LET z == y IN z)
Inv == x = 0
====
