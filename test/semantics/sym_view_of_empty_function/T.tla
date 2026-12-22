---- MODULE T ----
EXTENDS Naturals, TLC
CONSTANTS p1, p2
VARIABLES p, f
Init == p = p2 /\ f = [x \in {} |-> 1]
Next == p' = p /\ f' = f
Sym == Permutations({p1, p2})
View == <<p, [f EXCEPT !["a"] = 2]>>
====
