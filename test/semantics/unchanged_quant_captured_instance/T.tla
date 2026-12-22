---- MODULE T ----
EXTENDS Naturals
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == \E k \in {0} : LET I == INSTANCE M WITH c <- k, a <- x, b <- y IN I!Next
====
