---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == Init /\ [][Next]_x /\ (<>(x = 1) => <>(x = 2))
Inv == x = 0
====
