---- MODULE T ----
VARIABLE x
Init == \land x = 0
        \land x = 0
Next == UNCHANGED x
Inv == x = 0
====
