---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x, y
vars == <<x, y>>
ASSUME 1 = 2
Init == x = 0 /\ y = 0
Next == UNCHANGED vars
====
