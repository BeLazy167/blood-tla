---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET S == {<<i, j, h, IF i = 0 /\ j = 0 THEN {k \in Int : k = h} ELSE {}>> : i \in {0, 1}, j \in {0, 1}, h \in {3, 4}}
           p == CHOOSE p \in S : p[1] = 0 /\ p[2] = 0 /\ p[3] = 4 IN 4 \in p[4] /\ ~(3 \in p[4])
====
