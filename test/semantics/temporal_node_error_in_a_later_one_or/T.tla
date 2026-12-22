---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == \/ x = 0 /\ x' \in {1, 2}
        \/ x = 1 /\ x' \in {3, 4}
        \/ x > 2 /\ x' = 0
Spec == Init /\ [][Next]_x
Prop == ~[](x < 2 \/ (x = 9 /\ <>(x = 1)) \/ (1 \div (3 - x) = 5 /\ <>(x = 0)))
====
