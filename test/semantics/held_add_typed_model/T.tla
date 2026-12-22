---- MODULE T ----
EXTENDS Integers, FiniteSets
CONSTANTS A_a, m
VARIABLES s, n
Init == s = {<<m, 0>>} /\ n = 0
Next == n < 3 /\ n' = n + 1 /\ s' = s \cup {<<IF n = 1 THEN A_a ELSE n + 5, n * 300>>}
Inv == Cardinality(s) < 9
====
