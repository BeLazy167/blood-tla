---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
LOCAL INSTANCE Part WITH v <- x
Init == x = 0
Next == UNCHANGED vs
Inv == x = 0
====
