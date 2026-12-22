---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES s, n
Init == s = {} /\ n = 0
Next == \/ n < 4 /\ n' = n + 1 /\ s' = {[a |-> i, b |-> (i * 37) % 1000] : i \in 1..(62 + n)}
        \/ n > 1 /\ n' = 9 /\ s' = {m \in s : m.a > 60}
        \/ n > 1 /\ n' = 8 /\ \E m \in {m \in s : m.a > 63} : s' = {m}
Inv == n > 7 => \A m \in s : m.a > 60
====
