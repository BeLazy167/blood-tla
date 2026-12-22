---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
Spec == Init /\ [][Next]_x /\ (\A i \in 0..69 : []<>(i < 65 \/ x = 0))
Prop == []<>(x = 1)
====
