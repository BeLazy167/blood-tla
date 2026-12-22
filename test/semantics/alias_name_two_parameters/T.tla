---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P2(a, b) == a
Init == x = 0
Next == x' = (x + 1) % 3
Inv == x < 1
====
