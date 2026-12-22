---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
vars == x
Spec == Init /\ [][Next]_vars
A == INSTANCE Abs WITH a <- 0, b <- x
Prop == A!P /\ A!Q
====
