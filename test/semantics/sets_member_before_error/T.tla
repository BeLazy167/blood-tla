---- MODULE T ----
\* TLC looks at the smaller set first, for which the rule of the other side fails.
EXTENDS Integers, FiniteSets
VARIABLES x, y
Init == x = 0 /\ y = 0
T == {p \in SUBSET (0..60) : 6 \div Cardinality(p) > 2}
Next == x < 20 /\ x' = x + 1 /\ y' = IF {{1, 2, 3, 4}, {q \in {x * 2 + 10} : q < 40}} \subseteq T THEN 1 ELSE 0
====
