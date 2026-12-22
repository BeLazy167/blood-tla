---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x \in 0..1
\* The step from 1 fails while the members of a set are put in order. Before it, 2 is compared with a string
Next == \/ x = 0 /\ x' = 2
        \/ x = 1 /\ {{1}, {s \in SUBSET {1} : 1 \div 0 = 1}} # {} /\ x' = 3
Inv == x # 2 \/ x = "a" \/ x = 2
====
