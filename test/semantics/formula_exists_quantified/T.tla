---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == Init /\ [][Next]_x /\ \E i \in {1} : <>(x = i)
Inv == x = 0
====
