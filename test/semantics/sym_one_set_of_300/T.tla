---- MODULE T ----
EXTENDS Naturals, TLC
CONSTANTS p1, p2
VARIABLES f
Init == f = [p \in {p1, p2} |-> IF p = p1 THEN 1..300 ELSE {1}]
Next == f' = [p \in {p1, p2} |-> IF p = p1 THEN 1..300 ELSE {1, 2}]
Sym == Permutations({p1, p2})
====
