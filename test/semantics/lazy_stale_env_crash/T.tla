---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == LET S == {<<10*j+i, IF i = 0 THEN {k \in Int : k = j} ELSE {}>> :
             i \in {0, 1}, j \in {0}}
    Blind(a,b,c,d,e) == a+b+c+d+e
    T0 == CHOOSE p \in S : p[1] = 0
IN Blind(1,2,3,4,5) = 15 /\ 0 \in T0[2]
====
