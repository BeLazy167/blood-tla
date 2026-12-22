---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == IF <>(x = 1) THEN []<>(x = 9) ELSE []<>(x = 0)
====
