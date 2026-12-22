---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES es, n
RECURSIVE All(_)
All(S) == LET T == S \cup {e[2] : e \in {f \in es : f[1] \in S}} IN IF T = S THEN S ELSE All(T)
Init == es = {} /\ n = 1
Next == \E x, y \in 1..4 : <<x, y>> \notin es /\ Cardinality(es) < 3 /\ es' = es \cup {<<x, y>>} /\ n' = Cardinality(All({1}))
Inv == n <= Cardinality(All({1}))
====
