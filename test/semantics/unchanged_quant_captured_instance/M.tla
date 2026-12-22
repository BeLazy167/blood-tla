---- MODULE M ----
CONSTANT c
VARIABLES a, b
vars == <<a, b>>
Next == a = c /\ UNCHANGED vars
====
