---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES s, n, r
Init == s = {} /\ n = 0 /\ r = 0
Next == \/ n < 2 /\ n' = n + 1 /\ r' = r /\ s' = {[a |-> i + n, b |-> (i * 37 + n) % 1000] : i \in 1..(63 + n)}
        \/ n = 2 /\ n' = 3 /\ s' = s \cup {[a |-> 90 + n, b |-> n]} /\ r' = r
        \/ n > 1 /\ n' = n /\ s' = s /\ r' = Cardinality({m \in s : m.a > 60})
        \/ n > 1 /\ n' = n /\ s' = {m \in s : m.a > 60} /\ r' = r
Inv == r # 6
====
