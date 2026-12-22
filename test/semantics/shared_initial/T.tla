---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S(k) == IF PrintT(<<k>>) THEN {1, 2} ELSE {}
Init == \E a, b \in S(1) : x = a + b
Next == x' = x
Inv == x < 9
====
