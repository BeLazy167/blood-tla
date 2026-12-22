---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, b
Init == x = 0 /\ b = TRUE
Next == x' = (x + 1) % 3 /\ b' = (x # 1)
vars == <<x, b>>
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == []b
====
