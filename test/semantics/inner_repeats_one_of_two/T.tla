---- MODULE T ----
EXTENDS Naturals
VARIABLES x, w
---- MODULE Sub ----
EXTENDS Naturals
VARIABLES w, v
G == w + 1
====
I == INSTANCE Sub WITH v <- x
J == I!G
Init == x = 0 /\ w = 0
Next == x' = (x + 1) % 3 /\ UNCHANGED w
Spec == Init /\ [][Next]_x
Inv == J > 0
====
