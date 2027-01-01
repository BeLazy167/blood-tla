---- MODULE T ----
EXTENDS Integers
VARIABLES y
J(r) == INSTANCE A WITH x <- y
Init == y = 0
Next == y < 9 /\ y' = J(1)!W
====
