---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == (x < 5 /\ x' = x + 1) \/ (x = 2 /\ x' = 0)
vars == x
Spec == Init /\ [][Next]_vars
Prop == [](x = 1 => [](x = 1))
====
