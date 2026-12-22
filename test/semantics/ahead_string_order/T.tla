---- MODULE T ----
\* The order of "a" and "{}" is that of their making. Whoever works F out ahead must not leave "{}" behind without a place.
EXTENDS TLC
VARIABLE x
F == [s \in SUBSET {1} |-> ToString(s)]
Init == x = CHOOSE str \in {"a", F[{}]} : TRUE
Next == x' = x
Inv == x = "a"
====
