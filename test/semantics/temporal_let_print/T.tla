---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET F(p) == []<>(PrintT(<<"p", p>>) /\ x = p) IN F(2)
====
