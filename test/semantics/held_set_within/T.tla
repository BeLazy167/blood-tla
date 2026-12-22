---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES s, t, seen
M(a, b) == [t |-> "m", a |-> a, b |-> (a * 37 + b * 411) % 1000]
All == [t : {"m", "n"}, a : 0..9, b : 0..999]
Init == s = {} /\ t = {} /\ seen = {}
Next == \/ Cardinality(s) < 2 /\ \E a, b \in 1..2 : s' = s \cup {M(a, b)} /\ t' = t /\ seen' = seen
        \/ Cardinality(t) < 2 /\ \E a, b \in 1..2 : t' = t \cup {M(a, b)} /\ s' = s /\ seen' = seen
        \/ s \subseteq t /\ seen' = seen \cup {Cardinality(s)} /\ s' = s /\ t' = t
        \/ M(1, 1) \in s /\ (CHOOSE z \in t \cup s : TRUE) \notin t /\ seen' = seen \cup {3} /\ s' = s /\ t' = t
        \/ \E z \in s : z \in t /\ z.a = 2 /\ seen' = seen \cup {4} /\ s' = s /\ t' = t
Inv == s \subseteq All
====
