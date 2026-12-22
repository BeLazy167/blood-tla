---- MODULE T ----
EXTENDS Integers
VARIABLE x
Fair(i) == <>(x = i)
Init == x = 0
Next == x' = 1
Spec == Init /\ [][Next]_x /\ Fair(1)
Inv == x = 0
====
