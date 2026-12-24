---- MODULE T ----
VARIABLE x
I1 == INSTANCE M1
I2 == INSTANCE M2 WITH v <- x
Init == x = 0
Next == x' = x
====
