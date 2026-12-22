---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES h, y
Init == h \in {<<1, 2, 3, 4, 5, 6, 7, 8, 9>>, <<{1}>>} /\ y = 0
Next == h' = h /\ y' = (y + 1) % 4
Limit == (\A i \in 1..Len(h) : i < 9) \/ y < 2
====
