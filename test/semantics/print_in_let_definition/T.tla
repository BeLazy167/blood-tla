---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == IF PrintT(<<x>>) THEN 1 ELSE 2
Init == x = 0
Next == UNCHANGED x
Inv == LET d == P IN d = 1 /\ d = 1
====
