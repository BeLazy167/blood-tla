---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Spec == Init /\ [][Next]_vars /\ WF_<<x, 1 \div (2 - x)>>(Next)
Prop == <>(x = 1)
====
