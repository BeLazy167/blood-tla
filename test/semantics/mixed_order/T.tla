---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x = 0 /\ x' = Cardinality({<<1, 2>>, <<1>>, <<>>, <<2>>}) + Cardinality({{1}, {}, {1, 2}})
====
