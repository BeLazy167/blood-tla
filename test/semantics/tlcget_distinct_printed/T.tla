---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLES x, y
Init == x \in 0..2 /\ y = 0
Next == (x' = (x + 1) % 7 /\ y' = y) \/ (y' = (y + 1) % 7 /\ x' = x)
Few == PrintT(<<x, y, TLCGet("distinct")>>) /\ TLCGet("distinct") < 15
====
