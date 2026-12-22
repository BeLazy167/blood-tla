---- MODULE T ----
VARIABLE x
Init == x = 0
Next == (x = 0 /\ x' = 1) \/ (x = 1 /\ x' = 0) \/ (x = 1 /\ x' = 2)
Spec == Init /\ [][Next]_x
P1 == [](x = 1 => [](x # 0))
P2 == []<>(x = 0)
====
