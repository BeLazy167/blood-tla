---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S(k) == IF PrintT(<<k>>) THEN {1, 2} ELSE {}
Act(k) == \E a \in S(k) : x < 3 /\ x' = x + a
Init == x = 0
Next == [\E a \in S(1) : x < 3 /\ x' = x + a]_x
Inv == x < 3
====
