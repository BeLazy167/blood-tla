---- MODULE T ----
VARIABLE x
Init == x = 0
Next == x' = 0
Spec == Init /\ [][Next]_x
A == INSTANCE Abs WITH a <- 0
Prop == A!Prop
====
