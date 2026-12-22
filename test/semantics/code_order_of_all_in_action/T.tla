---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == /\ \A i \in {1, 2} : IF i = 1 THEN x' = 1 - x ELSE x' < 5
        /\ y' = 1 - y
====
