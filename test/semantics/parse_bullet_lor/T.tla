---- MODULE T ----
VARIABLE x
Init == \lor x = 0
        \lor x = 1
Next == UNCHANGED x
Inv == x \in {0, 1}
====
