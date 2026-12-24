---- MODULE T ----
EXTENDS Naturals
VARIABLE x
---- MODULE Sub ----
EXTENDS Naturals
VARIABLE w
G == w + 1
====
VARIABLE w
I == INSTANCE Sub WITH w <- x
J == I!G
Init == x = 0 /\ w = 0
Next == x' = (x + 1) % 3 /\ UNCHANGED w
Spec == Init /\ [][Next]_x
Inv == J > 0
====
