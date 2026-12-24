---- MODULE T ----
VARIABLE x
P == [](L:: x' = x)
Init == x = 0
Next == x' = x
====
