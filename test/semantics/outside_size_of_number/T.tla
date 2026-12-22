---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES a, b, n
Init == a = {2} /\ b = {2} /\ n = 0
\* a gets the stored value that b has, a set or in the end a number
Next == n' = n + 1 /\ a' = b /\ b' = IF n = 2 THEN 7 ELSE IF n > 2 THEN b ELSE b \cup {n * 400 + 1}
\* The entry with n = 4 is outside before Second is looked at. So nothing has shown that a is a set there, and I fails on it
First == n < 4
Second == Cardinality(a) < 9
I == Cardinality(a) >= 0
====
