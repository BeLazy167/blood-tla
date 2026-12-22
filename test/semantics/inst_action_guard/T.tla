---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
vars == x
A == INSTANCE Abs WITH a <- x % 3
Next == A!Go /\ x' = (x + 1) % 6
Inv == x < 2
Spec == Init /\ [][Next]_vars
Prop == [](x < 2)
====
