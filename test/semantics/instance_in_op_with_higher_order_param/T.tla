---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Run(F(_)) == LET I == INSTANCE M WITH c <- F(1) IN I!Val
Inc(a) == a + 1
Init == x = Run(Inc)
Next == UNCHANGED x
====
