---- MODULE T ----
\* The code asks where it would put two sets of sequences in order.
EXTENDS Integers, FiniteSets, Sequences
VARIABLES S1, S2, q, x
Init == S1 = {<<0>>, <<1>>, <<2>>, <<3>>, <<4>>} /\ S2 = {<<0>>, <<1>>, <<2>>, <<3>>, <<4>>} /\ q = <<>> /\ x = 0
Next ==
  /\ x' = (x + 1) % 5
  /\ q' = IF Len(q) < 4 THEN Append(q, x) ELSE <<x>>
  /\ ((\E a \in {S1, S2} : S1' = a /\ S2' = S1) \/ (S1' = S1 /\ S2' = S2) \/ (x = 4 /\ S1' = {q} /\ S2' = {q}))
====
