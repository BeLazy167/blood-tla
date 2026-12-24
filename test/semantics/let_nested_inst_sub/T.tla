---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
Outer(p) == INSTANCE Mid WITH u <- <<x + p, 5>>
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x
I == PrintT(<<x, Outer(1)!Op(2), Outer(2)!Op(3)>>)
====
