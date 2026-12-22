---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
F(Op(_)) == Op(2)
Spec == Init /\ [][Next]_x /\ F(LAMBDA p : []<>(x = p))
Prop == <>(x = 2)
====
