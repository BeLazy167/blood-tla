---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Sizes == {[1..n -> 1..2] : n \in {4, 1, 3}}
VARIABLES x, f
Init == x = 0 /\ f = {}
Next == x < 3 /\ x' = x + 1 /\ \E S \in Sizes : Cardinality(S) = 2 * (x + 1) /\ f' = S
Inv == Cardinality(Sizes) = 3 /\ Cardinality(UNION Sizes) = 26
====
