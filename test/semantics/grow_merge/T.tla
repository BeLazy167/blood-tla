---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE m
Init == m = [x \in {} |-> 0]
Next == \E k \in {"a", "b", "c"}, v \in 0..1 : m' = (k :> v) @@ m
Inv == Cardinality(DOMAIN m) < 3
====
