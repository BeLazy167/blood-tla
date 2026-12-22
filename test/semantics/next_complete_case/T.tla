---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ CASE TRUE -> TRUE \/ TRUE [] OTHER -> FALSE
Inv == x < 2
====
