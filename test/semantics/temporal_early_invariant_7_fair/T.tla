---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1
Small == x < 3
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P0 == [](x = 1 => <>(x = 9))
P1 == [](x = 1 => [](x # 1))
P2 == [](x = 1 => [](x # 0))
P3 == <>[](x # 2)
P4 == <>(x = 3)
====
