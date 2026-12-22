---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
ws == <<y>>
vs == <<x, ws>>
Init == x = 0 /\ y = 0
Next == x' = 1 /\ y' = 1
Spec == Init /\ [][Next]_vs
Inv == TRUE
====
