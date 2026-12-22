---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Part WITH v <- x
Init == x = 0
Next == [FALSE]_(I!vs)
Inv == x = 0
====
