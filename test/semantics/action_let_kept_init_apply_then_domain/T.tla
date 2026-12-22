---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Two(p) == p /\ p
Init == x \in {1, 2} /\ LET f == [i \in {1, 2} |-> IF i = 1 THEN x ELSE 1 \div 0] IN f[1] = x /\ y = DOMAIN f
Next == UNCHANGED <<x, y>>
Inv == TRUE
====
