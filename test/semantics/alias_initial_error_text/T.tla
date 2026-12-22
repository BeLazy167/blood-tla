---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, z
Init == x = 0 /\ z = <<1>>
Next == UNCHANGED <<x, z>>
Inv == x = 1
A == [y |-> 1 \div 0]
====
