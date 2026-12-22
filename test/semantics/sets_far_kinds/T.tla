---- MODULE T ----
\* A piece of names among pieces of numbers is an error, also when nothing looks at the members.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next == x < 4 /\ x' = (IF \E p \in ({{(q + x) % 50 : q \in p} : p \in Z} \cup {{"a"}}) : Cardinality(p) = 7 THEN 1 ELSE x + 1) /\ Z' = {{(q + x) % 50 : q \in p} : p \in Z}
====
