---- MODULE T ----
EXTENDS Naturals, TLC
CONSTANTS p1, p2, p3
VARIABLES x
Init == x \in {p1, p2, p3}
Next == x' = x
Sym == IF PrintT("sym") THEN Permutations({p1, p2, p3}) ELSE {}
====
