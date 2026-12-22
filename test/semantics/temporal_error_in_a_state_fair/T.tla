---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 9
Spec == Init /\ [][Next]_x /\ []<>(1 \div (3 - x) = 1)
Prop == []<>(x = 0)
====
