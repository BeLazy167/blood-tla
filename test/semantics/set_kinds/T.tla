---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE s
Init == s \in SUBSET {1, 2, 3}
Next == s' = {x + y : x \in s, y \in {0, 1}} \cap (1..3) \/ s' = (UNION {s, {2}}) \ {1} \/ s' = {x \in s : x % 2 = 1}
Inv == Cardinality(s) <= 3 /\ s \subseteq 1..3
====
