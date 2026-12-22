---- MODULE T ----
\* CHOOSE and equality of sets of sequences that grow.
EXTENDS Integers, FiniteSets, Sequences
VARIABLES S, q, x
Init == S = {<<>>, <<1>>} /\ q = <<>> /\ x = 0
Next ==
  /\ x < 6 /\ x' = x + 1 /\ q' = Append(q, (x * 5) % 7)
  /\ S' = IF S = {<<>>, <<1>>, q} \/ q \in S THEN (S \cup {q}) \ {CHOOSE s \in S : TRUE} ELSE S \cup {q, <<x>>}
====
