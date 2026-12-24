---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = 0
Next == x < 3 /\ x' = x + 1 /\ y' = Assert(x < 1, <<"bad", x>>)
====
