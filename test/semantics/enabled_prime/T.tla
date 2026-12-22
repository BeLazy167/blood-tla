---- MODULE T ----
VARIABLE x
Init == x = 0
Next == x' = 0
Inv == ENABLED Next'
====
