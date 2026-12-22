---- MODULE T ----
EXTENDS Naturals, TLC
CONSTANTS p1, p2
VARIABLES x, y
Init == x = p1 /\ y = 0
Next == (y = 0 /\ x' = p2 /\ y' = 1) \/ (y = 1 /\ UNCHANGED <<x, y>>)
Sym == Permutations({p1, p2})
View == IF PrintT(<<x, y>>) THEN <<x, y>> ELSE <<x, y>>
====
