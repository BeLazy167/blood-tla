---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S(k) == IF PrintT(<<k>>) THEN {1, 2} ELSE {}
Ff[a, b \in S(1)] == a
Init == x = 0
Next == UNCHANGED x
Inv == \E <<a, b>> \in S(1) \X S(2), c, d \in S(3) : a = d /\ c # d
====
