---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES W, V, n, r
M(i) == [a |-> i, b |-> (i * 37) % 1000, c |-> <<i, i + 1>>]
\* The same as M(i), but not known ahead, so there are too many possible values for a bit each
N(i) == [a |-> i + n - n, b |-> (i * 37 + n - n) % 1000, c |-> <<i, i + 1>>]
Hi == {m \in W : m.a > 7}
Lo == {m \in W : m.a <= 7}
Count(S) == IF S = {} THEN 0 ELSE Cardinality(S)
Init == W = {M(6), M(9)} /\ V = {M(9)} /\ n = 0 /\ r = <<0, 0>>
Grow == n < 4 /\ n' = n + 1 /\ \E i \in {3, 8, 11} : ((W' = W \cup {N(i)} /\ V' = V) \/ (V' = V \cup {N(i)} /\ W' = W)) /\ r' = r
RECURSIVE Sum(_)
Sum(S) == IF S = {} THEN 0 ELSE LET m == CHOOSE m \in S : TRUE IN m.a + Sum(S \ {m})
RECURSIVE Hits(_, _)
Hits(S, k) == IF k = 0 THEN 0 ELSE (IF M(k) \in S THEN 1 ELSE 0) + Hits(S, k - 1)
Next == Grow \/ (r' = <<Sum(Hi), Hits(Hi, 6 + n)>> /\ UNCHANGED <<W, V, n>>)
====
