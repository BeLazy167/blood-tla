---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES W, V, n, r
M(i) == [a |-> i, b |-> (i * 37) % 1000, c |-> <<i, i + 1>>]
\* The same as M(i), but not known ahead, so there are too many possible values for a bit each
N(i) == [a |-> i + n - n, b |-> (i * 37 + n - n) % 1000, c |-> <<i, i + 1>>]
Hi == {m \in W : m.a > 7}
Lo == {m \in W : m.a <= 7}
Count(S) == IF S = {} THEN 0 ELSE Cardinality(S)
Init == W = {M(i) : i \in 1..70 \ {3, 8, 11}} /\ V = {M(9)} /\ n = 0 /\ r = <<0, 0>>
Grow == n < 3 /\ n' = n + 1 /\ \E i \in {3, 8, 11} : ((W' = W \cup {N(i)} /\ V' = V) \/ (V' = V \cup {N(i)} /\ W' = W)) /\ r' = r
Look == LET f == [[i \in 1..2 |-> W] EXCEPT ![(n % 2) + 1] = Hi] IN r' = <<Cardinality(f[1]), IF M(6) \in f[2] THEN 1 ELSE 0>> /\ UNCHANGED <<W, V, n>>
Next == Grow \/ Look
====
