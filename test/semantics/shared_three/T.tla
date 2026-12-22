---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S(k) == IF PrintT(<<k>>) THEN {1, 2} ELSE {}
Ff[a, b \in S(1)] == a
Init == x = 0
Next == UNCHANGED x
Inv == \E a, b, c \in S(1) : a # b /\ b # c /\ a = c
====
