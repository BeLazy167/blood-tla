---- MODULE Part ----
EXTENDS Naturals
CONSTANT c
VARIABLE v
P == v + c
Init == v = 0
Next == v' = (v + 1) % 4
Spec == Init /\ [][Next]_v
Small == v < 2
Sh(a) == a + c
Use == P + 0
Rec == [y |-> v + 1]
====
