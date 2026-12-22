---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == \EE y : Init /\ [][Next]_x
Inv == x = 0
====
