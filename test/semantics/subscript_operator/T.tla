---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
vs(a) == <<x, y>>
Init == x = 0 /\ y = 0
Next == x' = 1 /\ y' = 1
Spec == Init /\ [][Next]_(vs(1))
Inv == TRUE
====
