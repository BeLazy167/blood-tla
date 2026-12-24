---- MODULE T ----
VARIABLE x
I == INSTANCE M WITH c <- [](x = 0)
Init == x = 0
Next == x' = x
====
