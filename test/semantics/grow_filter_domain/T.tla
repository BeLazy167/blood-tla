---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE m
Init == m = [x \in {} |-> 0]
Next == \/ \E k \in 1..3 : m' = [x \in DOMAIN m \cup {k} |-> IF x = k THEN 1 ELSE m[x]]
        \/ \E k \in DOMAIN m : m' = [x \in DOMAIN m \ {k} |-> m[x]]
Inv == Cardinality(DOMAIN m) <= 3
====
