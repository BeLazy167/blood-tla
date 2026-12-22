---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES es, seen
RECURSIVE Reach(_, _)
Reach(S, k) == IF k = 0 THEN S ELSE Reach(S \cup {y \in 1..4 : \E x \in S : <<x, y>> \in es}, k - 1)
Init == es = {} /\ seen = {1}
Next == \E x, y \in 1..4 : x # y /\ Cardinality(es) < 3 /\ es' = es \cup {<<x, y>>} /\ seen' = Reach({1}, 4)'
Inv == 1 \in seen /\ seen = Reach({1}, 4)
====
