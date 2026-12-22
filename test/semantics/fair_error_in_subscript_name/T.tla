---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
v2 == <<x, <<1 \div 0>>>>
Spec == Init /\ [][Next]_vars /\ WF_v2(Next)
Prop == <>(x = 1)
====
