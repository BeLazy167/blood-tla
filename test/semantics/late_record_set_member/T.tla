---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [a |-> 1, b |-> 1] \notin [a : {0}, b : {s \in SUBSET {1} : 1 \div 0 = 0}]
====
