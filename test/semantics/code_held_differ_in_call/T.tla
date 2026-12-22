---- MODULE T ----
EXTENDS Integers
VARIABLES h, k, y
Init == ((h = 1 /\ k = 2) \/ (h = {1} /\ k = {2})) /\ y = 0
Next == h' = h /\ k' = k /\ y' = (y + 1) % 3
Same(a, b) == a = b
Inv == ~Same(h, k) => y < 2
====
