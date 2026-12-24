---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y \in 1..4 /\ y /= 5
Next == x' = 1 - x /\ y' = y
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Q == <>[](x = 0)
R == []<>(x = 1)
====
