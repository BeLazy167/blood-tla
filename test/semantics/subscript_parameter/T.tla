---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
vs(a) == <<x, a>>
Init == x = 0 /\ y = 0
Next == x' = 1 /\ y' = 1
Spec == Init /\ [][Next]_(vs(y))
Inv == TRUE
====
