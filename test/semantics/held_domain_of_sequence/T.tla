---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets
VARIABLES q, d
Init == q = <<>> /\ d = {}
Next == \/ Len(q) < 3 /\ q' = Append(q, [a |-> Len(q) * 100, b |-> <<Len(q), Len(q) * 7>>]) /\ d' = d
        \/ q' = q /\ d' = (DOMAIN q) \cup {9}
        \/ q' = q /\ DOMAIN q = 1..2 /\ d' = {i \in DOMAIN q : i > 1}
Inv == Cardinality(d) < 4
====
