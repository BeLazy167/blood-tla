---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Op(-. _, a) == -. a
Inv == Op(LAMBDA u : u, 1) = 1
====
