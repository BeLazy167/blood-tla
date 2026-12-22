---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = 1
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == <>[][1 \div x' = 1]_x
====
