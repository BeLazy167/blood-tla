---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, y
Init == LET f == [i \in {1, 2} |-> IF i = x THEN 10 ELSE 1 \div 0] IN
        \/ (x = 1 /\ y = f[1])
        \/ (x = 2 /\ y = DOMAIN f)
Next == UNCHANGED <<x, y>>
====
