---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE Rev(_)
Rev(s) == IF s = <<>> THEN <<>> ELSE Append(Rev(Tail(s)), Head(s))
VARIABLES q, r
Init == q = <<>> /\ r = <<>>
Next == Len(q) < 4 /\ \E x \in 1..2 : q' = Append(q, x) /\ r' = Rev(Append(q, x))
Inv == Rev(r) = q
====
