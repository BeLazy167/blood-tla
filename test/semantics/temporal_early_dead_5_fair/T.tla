---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1
Small == x < 3
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P0 == <>[](x = 0)
P1 == [](x = 1 => [](x # 1))
P2 == [](x = 0 => <>(x = 1 /\ <>(x = 2)))
====
