---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = 0
Next == x < 3 /\ x' = x + 1 /\ y' = y /\ PrintT(<<"p", x>>)
Inv == x < 2
Spec == Init /\ [][Next]_vars
P == [][x' < 2]_vars
S == x = 0
L == x = 0 ~> x = 1
Q == <>[](x = 0)
====
