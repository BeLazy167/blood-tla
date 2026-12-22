---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES q
Some(S) == UNION {[1..n -> S] : n \in 0..4}
Init == q = <<>>
Next == Len(q) < 5 /\ \E i \in 0..3 : (Len(q) # 2 \/ i # 1) /\ q' = Append(q, i)
Inv == q \in Some(0..3) \/ (q[1] = 0 /\ q[5] < 2)
====
