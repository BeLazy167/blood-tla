---- MODULE T ----
EXTENDS Naturals
VARIABLES x, w
---- MODULE Sub ----
EXTENDS Naturals
VARIABLE w
G == w + 1
====
I == INSTANCE Sub WITH w <- x
J == I!G
Init == x = 0 /\ w = 0
Next == x' = (x + 1) % 3 /\ UNCHANGED w
Spec == Init /\ [][Next]_x
Inv == J > 0
====
