---- MODULE T ----
VARIABLE x
Init == x = [a |-> 1]
Next == x' = [x EXCEPT ! = 2]
Inv == TRUE
====
