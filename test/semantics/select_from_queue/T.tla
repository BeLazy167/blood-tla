---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, r
Init == q = <<>> /\ r = <<>>
Next == \/ Len(q) < 4 /\ \E x \in 0..2 : q' = Append(q, x) /\ r' = r
        \/ r' = SelectSeq(q, LAMBDA x : x > 0) /\ q' = <<>>
Inv == \A i \in 1..Len(r) : r[i] # 0
====
