---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x, y
vars == <<x, y>>
ASSUME 1 = "a"
Init == x = 0 /\ y = 0
Next == UNCHANGED vars
====
