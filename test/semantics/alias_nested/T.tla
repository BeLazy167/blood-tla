---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
Inv == x < 2
A == [y |-> [a |-> x, b |-> {x}]]
====
