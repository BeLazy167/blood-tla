---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Part WITH v <- x
M == INSTANCE Mid
Un(a) == UNCHANGED a
Init == x = 0
Next == UNCHANGED I!vs
Inv == x = 0
====
