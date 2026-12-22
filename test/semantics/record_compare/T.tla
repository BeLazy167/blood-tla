---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == (CHOOSE f \in {[a |-> 0, z |-> 0], [m |-> 0, b |-> 0]} : TRUE) = [a |-> 0, z |-> 0]
====
