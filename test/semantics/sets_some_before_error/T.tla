---- MODULE T ----
\* The same with a witness.
EXTENDS Integers, FiniteSets
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x < 20 /\ x' = x + 1 /\ y' = IF \E p \in {{1, 2}, {q \in {x * 2 + 10} : q < 40}} : 6 \div Cardinality(p) > 2 THEN 1 ELSE 0
====
