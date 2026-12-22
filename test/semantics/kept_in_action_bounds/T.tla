---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == \E p \in {<<i, IF i = 1 THEN {k \in Int : k = j} ELSE {}>> : i \in {1, 2}, j \in {4, 5}} : x' \in {4, 5} /\ x' \in p[2]
Inv == x # 5
====
