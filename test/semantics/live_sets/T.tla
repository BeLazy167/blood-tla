---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES s, t
Init == s = {1, 2, 3} /\ t = {}
Move == \E v \in s : s' = s \ {v} /\ t' = t \cup {v}
Back == t # {} /\ s' = s \cup t /\ t' = {}
Next == Move \/ Back
Spec == Init /\ [][Next]_<<s, t>> /\ WF_<<s, t>>(Move)
P == []<>(Cardinality(t) > 0)
Q == <>(s = {})
====
