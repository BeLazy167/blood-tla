---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Inc == x < 2 /\ x' = x + 1 /\ y' = y
Flip == y' = 1 - y /\ x' = x
Back == x = 2 /\ y = 1 /\ x' = 0 /\ y' = 0
Next == Inc \/ Flip \/ Back
vars == <<x, y>>
Spec == Init /\ [][Next]_vars /\ WF_vars(Next) /\ WF_vars(Flip)
V == x
Prop == []<><<Flip>>_y
====
