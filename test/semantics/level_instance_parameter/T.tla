---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I(p) == INSTANCE Sub WITH K <- p
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == I(x)!F[0] = 1
====
