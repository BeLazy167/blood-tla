---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

     Bad == CHOOSE a \in {1}: []TRUE
====
