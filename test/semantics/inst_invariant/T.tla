---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
vars == x
Spec == Init /\ [][Next]_vars
A == INSTANCE Abs WITH a <- x % 2
Inv == A!Ok
Prop == TRUE
====
