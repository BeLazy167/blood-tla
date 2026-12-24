---- MODULE T ----
EXTENDS Naturals
CONSTANT w
VARIABLE x
---- MODULE Sub ----
EXTENDS Naturals
CONSTANT w
G == w + 1
====
I == INSTANCE Sub WITH w <- 1
J == I!G
Init == x = 0
Next == x' = (x + 1) % 3
Spec == Init /\ [][Next]_x
Inv == J > 0
====
