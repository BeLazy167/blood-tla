---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
vars == x
Dbl(v) == v * 2 + 3
Spec == Init /\ [][Next]_vars
A == INSTANCE Abs WITH a <- x % 2, F <- Dbl
Prop == A!P
====
