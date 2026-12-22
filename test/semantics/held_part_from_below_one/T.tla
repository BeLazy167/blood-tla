---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES q, n, r
Init == q = <<[a |-> 1, b |-> <<5, 6>>], [a |-> 2, b |-> <<7, 8>>]>> /\ n = 3 /\ r = <<>>
Next == n > -3 /\ n' = n - 4 /\ q' = Append(q, [a |-> n + 100, b |-> <<n * 77, n>>]) /\ r' = SubSeq(q, n, 2)
Inv == Len(r) < 3
====
