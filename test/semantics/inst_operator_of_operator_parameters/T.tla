---- MODULE T ----
EXTENDS Integers
VARIABLES y
J(r) == INSTANCE A WITH x <- y
Init == y = 0
Next == y < 3 /\ y' = J(1)!W
Inv == y < 3
====
