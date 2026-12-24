---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
I1 == INSTANCE M1 WITH c <- 1, u <- 1
Init == x = 0 /\ y = 0
Next == \E p \in {0, 2} : LET q == 1 IN x' = q /\ y' = 1
====
