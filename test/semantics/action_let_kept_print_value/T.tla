---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Two(p) == p /\ p
Act(p) == x < 3 /\ x' = x + p /\ y' = p
Im == INSTANCE Pm WITH v <- IF PrintT(<<x>>) THEN 1 ELSE 2
Init == x = 1 /\ y = 0
Next == LET a == IF PrintT(<<x>>) THEN 1 ELSE 2 IN x < 3 /\ x' = x + a /\ y' = a
Inv == TRUE
====
