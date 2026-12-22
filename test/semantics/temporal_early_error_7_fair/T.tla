---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = x + 6 \div (3 - x)
Small == x < 3
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P0 == [](x = 1 => <>(x = 9))
P1 == [](x = 1 => [](x # 1))
P2 == [](x = 1 => [](x # 0))
P3 == <>[](x # 2)
P4 == <>(x = 3)
====
