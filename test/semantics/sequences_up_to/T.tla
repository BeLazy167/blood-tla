---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
Bounded(V, n) == UNION {[1..m -> V] : m \in 0..n}
VARIABLES q
Init == q = <<>>
Next == \E s \in Bounded({1, 2}, 3 - Len(q)) : q' = q \o s
Inv == Len(q) < 4
====
