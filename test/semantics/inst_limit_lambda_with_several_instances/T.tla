---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC
VARIABLE x
F(p) == INSTANCE M WITH w <- LAMBDA i : p * i
Next == x' = (x + F(x)!Sum + 1) % 13
Init == x = 0
Spec == Init /\ [][Next]_x
I == PrintT(<<x, F(1)!Sum, F(F(1)!At(2))!Sum>>)
====
