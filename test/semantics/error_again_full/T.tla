---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
VARIABLES y, s
Init == x = 0 /\ y = FALSE /\ s = 0
Next == (\E q \in {(CHOOSE b \in {{y, FALSE, y}, {TRUE, FALSE}} : FALSE)} : s < 5 /\ x' = 1 /\ UNCHANGED y /\ s' = s + 1) \/ UNCHANGED <<x, y, s>>
Spec == Init /\ [][Next]_<<x, y, s>> /\ TRUE
Prop == [](<>([](<>y)))
====
