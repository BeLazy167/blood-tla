---- MODULE T ----
EXTENDS Naturals
VARIABLES x, w
---- MODULE Mid ----
EXTENDS Naturals
VARIABLE u
---- MODULE Sub ----
EXTENDS Naturals
VARIABLE w
G == w + 1
====
K == INSTANCE Sub WITH w <- u
====
I == INSTANCE Mid WITH u <- x
J == I!K!G
Init == x = 0 /\ w = 0
Next == x' = (x + 1) % 3 /\ UNCHANGED w
Spec == Init /\ [][Next]_x
Inv == J > 0
====
