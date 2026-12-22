---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET F == [i \in {0, 1} |-> IF i = 0 THEN 0 ELSE 1 \div 0] IN <<F>>[1][0] = x
====
