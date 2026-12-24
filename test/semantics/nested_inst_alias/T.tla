---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Abs WITH x <- (x * 2)
Init == x = 0
Next == x < 2 /\ x' = x + 1
Inv == x < 2
A == [x |-> x, info |-> I!Rec]
====
