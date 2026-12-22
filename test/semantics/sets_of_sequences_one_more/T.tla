---- MODULE T ----
\* The code asks where it would put a sequence among others.
EXTENDS Integers, FiniteSets, Sequences
VARIABLES S, q, x
Init == S = {<<0>>, <<1>>, <<2>>, <<3>>, <<4>>} /\ q = <<>> /\ x = 0
Next ==
  /\ x' = (x + 1) % 5
  /\ q' = IF Len(q) < 4 THEN Append(q, x) ELSE <<x>>
  /\ ((S' = S) \/ (x = 1 /\ S' \in {S \cup {q : k \in {1}}, S}))
Small == Cardinality(S) <= 5
====
