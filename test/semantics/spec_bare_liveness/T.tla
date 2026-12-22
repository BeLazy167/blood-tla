---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Spec == Init /\ [][Next]_x /\ []<>(x = 1)
Inv == x = 1
====
