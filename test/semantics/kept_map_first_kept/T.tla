---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET S == {<<i, IF i = 0 THEN {k \in Int : k = j} ELSE {}>> : i \in {0, 1}, j \in {7}}
           p == CHOOSE p \in S : p[1] = 0 IN 7 \in p[2] /\ ~(0 \in p[2])
====
