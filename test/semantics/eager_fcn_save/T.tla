---- MODULE T ----
EXTENDS Integers
VARIABLE x
F == [i \in {0,1} |-> IF i = 0 THEN 0 ELSE 1 \div 0]
Init == x = 0
Next == UNCHANGED x
Inv == <<F>>[1][0] = x
====
