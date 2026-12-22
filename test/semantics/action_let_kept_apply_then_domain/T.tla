---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Two(p) == p /\ p
Act(p) == x < 3 /\ x' = x + p /\ y' = p
Im == INSTANCE Pm WITH v <- IF PrintT(<<x>>) THEN 1 ELSE 2
Init == x = 1 /\ y = 0
Next == LET f == [i \in {1, 2} |-> IF i = 1 THEN x ELSE 1 \div 0] IN x < 3 /\ x' = x + 1 /\ y' = IF f[1] = 1 THEN DOMAIN f ELSE {}
Inv == TRUE
====
