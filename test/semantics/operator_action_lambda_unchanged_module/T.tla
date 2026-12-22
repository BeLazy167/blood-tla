---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Part WITH O <- LAMBDA a, b : UNCHANGED a
Init == x = 0
Next == x < 3 /\ I!Do(x, 1)
Inv == x < 2
====
