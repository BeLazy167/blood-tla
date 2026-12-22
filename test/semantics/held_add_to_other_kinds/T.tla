---- MODULE T ----
EXTENDS Integers, FiniteSets
CONSTANTS m1, m2
VARIABLES s, n
Init == s = {<<m1, 5 * 100>>} /\ n = 0
Next == n < 3 /\ n' = n + 1 /\ (s' = s \cup {<<IF n = 1 THEN "a" ELSE m2, n * 300 + 7>>} \/ s' = s \cup {<<n + 1, n * 300 + 7>>})
Inv == Cardinality(s) < 9
====
