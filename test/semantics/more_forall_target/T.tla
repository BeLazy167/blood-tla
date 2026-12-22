---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == x'
Init == x = 1
Next == \A i \in {2} : P = i
Inv == x # 2
====
