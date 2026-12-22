---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == [](LET A1 == x < 3 /\ x' = x + 1 IN ENABLED A1)
====
