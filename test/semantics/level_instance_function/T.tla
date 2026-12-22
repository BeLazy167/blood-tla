---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Sub WITH v <- x
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == I!F[0] = 1
====
