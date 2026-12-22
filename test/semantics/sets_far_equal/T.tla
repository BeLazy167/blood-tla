---- MODULE T ----
\* One set of sets has all members of the other, which has one more.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next == x < 6 /\ x' = (IF {{(x + 4) % 50}, {x + 40}} = Z THEN 8 ELSE IF Z = {{(x + 4) % 50}, {x + 40}} THEN 9 ELSE x + 1) /\ Z' = {{IF x < 2 THEN 5 + x ELSE (q + 1) % 50 : q \in p} : p \in Z}
====
