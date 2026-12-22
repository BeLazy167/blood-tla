---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT mm
Init == x = 0
Next == x' = x + 1
Inv == x < 2
A == [i \in {<<1, 2>>} |-> x]
====
