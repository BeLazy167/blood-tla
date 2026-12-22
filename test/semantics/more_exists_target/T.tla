---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == x'
Init == x = 1
Next == \E i \in {2, 3} : P = i /\ i = x + 1
Inv == x # 3
====
