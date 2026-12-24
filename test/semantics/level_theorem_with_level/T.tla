---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
I == INSTANCE M WITH c <- x
Init == x = 0
Next == x' = x
====
