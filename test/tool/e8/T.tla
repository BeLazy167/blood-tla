---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x, y
vars == <<x, y>>
CONSTANT C
Init == x = 0 /\ y = C
Next == UNCHANGED vars
====
