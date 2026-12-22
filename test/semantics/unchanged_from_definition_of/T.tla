---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Part WITH v <- x
mine == I!vs
Init == x = 0
Next == UNCHANGED mine
Inv == x = 0
====
