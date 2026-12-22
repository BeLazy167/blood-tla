---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET F(A) == []<><<A>>_x IN F(1 \div (x' - x) = 1)
====
