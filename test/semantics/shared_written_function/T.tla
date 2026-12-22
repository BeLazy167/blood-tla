---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S(k) == IF PrintT(<<k>>) THEN {1, 2} ELSE {}
Ff[a, b \in S(1)] == a
Init == x = 0
Next == UNCHANGED x
Inv == [a, b \in S(1) |-> a + b] = [a, b \in S(2) |-> b + a]
====
