---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
MySpec == Spec
Prop == MySpec => []<>(x = 1)
====
