---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = <<>> /\ y = 0
Next == Len(x) < 6 /\ x' = Append(x, Len(x)) /\ y' = y
Inv == Len(x) <= 3
====
