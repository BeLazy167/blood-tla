---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(p) == INSTANCE M WITH w <- <<x + p, 7>>
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x
I == PrintT(<<x, F(1)!R(3), F(x)!R(2)>>)
====
