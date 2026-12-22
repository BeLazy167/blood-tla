---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES s, n, r
Init == s = {[a |-> 1, b |-> 100]} /\ n = 0 /\ r = 0
Next == n < 5 /\ n' = n + 1 /\ s' = s \cup {[a |-> n % 3, b |-> n * 111]} /\ r' = Cardinality(s \cap {[a |-> 1, b |-> 100], [a |-> 1, b |-> 111], [a |-> 0, b |-> 0]})
Inv == r < 3
====
