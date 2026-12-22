---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE q
Init == q = <<>>
Put == Len(q) < 3 /\ \E v \in {1, 2} : q' = Append(q, v)
Get == q # <<>> /\ q' = Tail(q)
Next == Put \/ Get
Spec == Init /\ [][Next]_q /\ WF_q(Get)
P == []<>(Len(q) < 3)
Q == []<>(q = <<>>)
====
