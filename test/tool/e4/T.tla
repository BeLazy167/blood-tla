---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x, y
vars == <<x, y>>
Init == x = 0
Next == UNCHANGED vars
====
