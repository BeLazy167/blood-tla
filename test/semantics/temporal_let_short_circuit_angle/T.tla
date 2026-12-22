---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET F(p) == []<><<x # 0 /\ x' = p>>_x IN F(3 \div x)
====
