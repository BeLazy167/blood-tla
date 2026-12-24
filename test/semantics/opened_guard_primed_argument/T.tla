---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Set(t, n) == t = n /\ y' = (y + 1) % 3
Init == x = 0 /\ y = 0
Next == \E n \in 0..1 : Set(x', n)
====
