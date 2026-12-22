---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES u, k
Parts(m) == {P \in SUBSET SUBSET (1..m) : UNION P = 1..m /\ \A I, J \in P : I # J => I \cap J = {}}
Init == k \in 1..4 /\ u = {1..k}
Next == k' = k /\ \E I \in u, p \in 1..3 : p \in I /\ p + 1 \in I /\ u' = (u \ {I}) \cup {{i \in I : i <= p}, {i \in I : i > p}}
Inv == u \in Parts(k) /\ ~(u \subseteq {S \in SUBSET (1..k) : Cardinality(S) = 1} /\ k = 4)
====
