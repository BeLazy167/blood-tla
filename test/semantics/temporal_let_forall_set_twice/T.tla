---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET F(S) == LET G(T) == \E i \in S \cup T : <>[](x = i) IN G({5}) IN F(0..3)
====
