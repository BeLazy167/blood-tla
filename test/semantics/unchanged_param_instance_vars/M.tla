---- MODULE M ----
CONSTANT c
VARIABLES a, b
vars == <<a, b>>
Init == a = c /\ b = c
Next == UNCHANGED vars
====
