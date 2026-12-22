---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [<<1, 2>> EXCEPT ![@] = 2] = <<2, 2>>
====
