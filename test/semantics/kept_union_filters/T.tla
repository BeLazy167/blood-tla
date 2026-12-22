---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET S == UNION {{<<j, {k \in Int : k = j}>>} : j \in {1, 2}}
           p == CHOOSE p \in S : p[1] = 1 IN 1 \in p[2] /\ ~(2 \in p[2])
====
