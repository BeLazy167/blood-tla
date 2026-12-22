---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 1 /\ y = <<0, 5>>
Next == x < 2 /\ x' = x + 1 /\ y' = y
Inv == y[x] = 0
====
