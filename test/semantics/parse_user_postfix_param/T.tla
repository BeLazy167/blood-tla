---- MODULE T ----
EXTENDS Integers
Apply(_ ^+, a) == a ^+
Inc(u) == u + 1
VARIABLE x
Init == x = Apply(Inc, 5)
Next == UNCHANGED x
Inv == x = 6
====
