---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y \in {0, 7}
Next == UNCHANGED vars
Spec == Init /\ [][Next]_vars
V == x
Other == y # 7 /\ [][Next]_vars
====
