---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
f == [i \in {\"a\"} |-> 0]
Inv == (f.a = 0) /\ x = 0
====
