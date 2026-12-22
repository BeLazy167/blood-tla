---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 2
Next == x' = 1 - (x % 2)
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == [](x < 2) => <>(x = 9)
====
