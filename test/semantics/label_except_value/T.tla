---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [<<1>> EXCEPT ![1] = L :: 2] = <<2>>
====
