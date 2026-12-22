---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
D == 1
Init == x = 0
Next == UNCHANGED x
Inv == LET d == IF PrintT(<<x>>) THEN 1 ELSE 2 IN d = 1 /\ d = 1
====
