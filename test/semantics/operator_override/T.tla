---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT Limit, Pick(_)
VARIABLE x
Small == 4
Lowest(S) == CHOOSE a \in S : \A b \in S : a <= b
Init == x = 0
Next == x < Limit /\ x' = Pick({x + 1, x + 2})
====
