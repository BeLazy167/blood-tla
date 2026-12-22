---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
A(i) == i >= 65 /\ Next
B(i) == i < 65 \/ x = 1
Spec == Init /\ [][Next]_x /\ (\A i \in 0..69 : []<><<A(i) \/ i < 65>>_x)
Prop == <>[](x = 0)
====
