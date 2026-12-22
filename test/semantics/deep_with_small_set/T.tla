---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES es, k
RECURSIVE Path(_, _, _, _)
Path(E, x, y, n) == n > 0 /\ (<<x, y>> \in E \/ \E z \in 0..3 : <<x, z>> \in E /\ Path(E, z, y, n - 1))
RECURSIVE Longest(_, _)
Longest(E, S) == IF S = {} THEN 0 ELSE LET e == CHOOSE e \in S : \A f \in S : e[1] >= f[1] IN (IF e \in E THEN 1 ELSE 0) + Longest(E \ {e}, S \ {e})
Init == es = {<<0, 1>>} /\ k = 1
Add == \E x, y \in 0..3 : x < y /\ Cardinality(es) < 3 /\ es' = es \cup {<<x, y>>} /\ k' = k
Next == \/ Add
        \/ k < 3 /\ k' = k + 1 /\ es' = es
Inv == Path(es, 0, 3, k) => Longest(es, es) < 3
====
