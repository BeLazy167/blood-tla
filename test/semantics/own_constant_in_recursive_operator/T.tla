---- MODULE T ----
EXTENDS Integers
VARIABLE x
A == INSTANCE Abs WITH a <- 0, n <- x + 1
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x
Prop == A!Spec
====
