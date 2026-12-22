---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = 1 /\ y' = 1
Spec == Init /\ [][Next]_([a |-> x, b |-> y])
Inv == TRUE
====
