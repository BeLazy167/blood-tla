---- MODULE T ----
EXTENDS Integers, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (LET f == [i \in {1, 2} |-> IF i = 1 THEN 1 ELSE 1 \div 0] IN IF 1 \in DOMAIN f THEN 1 ELSE 0)
====
