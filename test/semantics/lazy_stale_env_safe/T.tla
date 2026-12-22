---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == LET S == {<<10*j+i, IF i = 0 THEN {k \in Int : k = j} ELSE {}>> :
             i \in {0, 1}, j \in {0, 1}}
    T0 == CHOOSE p \in S : p[1] = 0
IN 0 \in T0[2]
====
