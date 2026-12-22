---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, y
Init == x = 1 /\ y = 0
Next == LET f == [i \in {1, 2} |-> IF i = 1 THEN x ELSE 1 \div 0] IN
        /\ x < 2
        /\ x' = x + 1
        /\ y' = IF f[1] = 1 THEN DOMAIN f ELSE {}
====
