---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Go == x < 2 /\ x' = x + 1 /\ y' = 1 - y
Stay == x' = x /\ y' \in 0..2
Back == x = 2 /\ y = 0 /\ x' = 0 /\ y' = y
Next == Go \/ Stay \/ Back
vars == <<x, y>>
Spec == Init /\ [][Next]_vars /\ WF_vars(Go) /\ SF_vars(Back)
V == <<x, y = 2>>
Prop == []<>(x = 0)
====
