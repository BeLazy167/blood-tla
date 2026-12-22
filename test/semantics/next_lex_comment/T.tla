---- MODULE T ----
VARIABLE x
Init == x = 0
Next == \/ UNCHANGED x
        (* comment (* nested *) *)
        \/ x' = 1
Inv == x = 0
====
