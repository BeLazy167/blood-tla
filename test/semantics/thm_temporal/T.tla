---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
THEOREM Init /\ [][Next]_x => []Inv
Inv == TRUE
====
