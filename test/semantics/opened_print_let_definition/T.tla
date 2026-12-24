---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = x
Inv == LET I == INSTANCE M WITH c <- Print("c", x)
       IN I!Op(1) >= 0
====
