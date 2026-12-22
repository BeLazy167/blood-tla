---- MODULE T ----
\* The larger set is a witness, but TLC looks at the smaller one first, which is empty in the end.
EXTENDS Integers, FiniteSets
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x < 20 /\ x' = x + 1 /\ y' = IF \E p \in {{x * 2 + 10, 90, 91}, {q \in {x * 2 + 10} : q < 40}} : (CHOOSE q \in p : TRUE) > 5 THEN 1 ELSE 0
====
