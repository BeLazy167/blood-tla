---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, z
Init == x = 0 /\ z = 5
Next == x' = 1 /\ z' = 6
Inv == x = 0
A == [y |-> 1 \div 0]
====
