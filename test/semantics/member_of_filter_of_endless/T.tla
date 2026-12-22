---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q
Good == {s \in Seq(1..3) : \A i \in 1..Len(s) : s[i] # 2}
Init == q = <<>>
Next == Len(q) < 3 /\ \E x \in 1..3 : q' = Append(q, x) /\ q' \in Good
Inv == q \in Good /\ q # <<3, 1, 3>>
====
