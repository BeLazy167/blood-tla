---- MODULE T ----
VARIABLE x
Init == x = 0
Next == CASE x = 0 -> x' = 0 [] x = 0 -> x' = 1 [] OTHER -> FALSE
Inv == x = 0
====
