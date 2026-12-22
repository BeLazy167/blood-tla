---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
U == 2147483648
Init == x = 0
Next == UNCHANGED x
Inv == Nope
====
