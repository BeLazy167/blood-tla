---- MODULE T ----
EXTENDS Integers, FiniteSets, TLC
Result == LET f == [i \in {1, 2} |-> IF i = 1 THEN 1 ELSE 1 \div 0] IN IF f[1] = 1 THEN Cardinality(DOMAIN [f EXCEPT ![1] = 2]) ELSE 0
VARIABLE x
Init == x = Result
Next == UNCHANGED x
====
