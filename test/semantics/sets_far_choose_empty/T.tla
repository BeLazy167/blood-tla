---- MODULE T ----
\* At the end there is nothing left to choose from. An unused place in the row would pass the test.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next == x < 6 /\ x' = x + 1 /\ Z' = {{(q + 7) % 50 : q \in p} : p \in Z \ {CHOOSE p \in Z : p # {x + 90}}}
====
