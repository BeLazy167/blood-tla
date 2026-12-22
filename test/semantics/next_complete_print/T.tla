---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ (PrintT(<<1>>) \/ PrintT(<<2>>))
Inv == x < 2
====
