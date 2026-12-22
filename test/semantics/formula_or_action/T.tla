---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == Init /\ [][Next]_x /\ (<>(x = 1) \/ x' = 1)
Inv == x = 0
====
